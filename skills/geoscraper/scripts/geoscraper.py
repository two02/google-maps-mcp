"""One GeoScraper REST request per invocation. Requires Python 3.10+."""

import argparse
import ipaddress
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def request_data(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("credits", help="Check your balance (free)")
    search = commands.add_parser("search", help="Search one Maps page (2 credits)")
    search.add_argument("query")
    search.add_argument("location")
    search.add_argument("--page", type=int, default=0)
    email = commands.add_parser(
        "email", help="Research one business website (3 credits)"
    )
    email.add_argument("url")
    email.add_argument("--context", default="")
    args = parser.parse_args(argv)
    if args.command == "credits":
        return "/user/usage", {}
    if args.command == "search":
        if (
            not args.query.strip()
            or not args.location.strip()
            or not 0 <= args.page <= 1000
        ):
            parser.error("Supply a query, location and page between 0 and 1000.")
        return "/google/map/results", {
            "query": args.query,
            "ll": args.location,
            "start": args.page,
        }

    try:
        site = urlsplit(args.url)
        host = site.hostname or ""
        port = site.port
    except ValueError:
        parser.error("Invalid website URL.")
    if (
        site.scheme not in ("https", "http")
        or not host
        or "." not in host
        or site.username is not None
        or port not in (None, 80, 443)
        or site.query
        or site.fragment
        or host.endswith((".local", ".localhost", ".internal"))
    ):
        parser.error(
            "Use a public business URL without credentials, query or fragment."
        )
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        parser.error("Supply a business domain, not an IP address.")
    if len(args.context) > 500:
        parser.error("Context must not exceed 500 characters.")
    data = {"url": args.url, "use_llm": True, "enrich_people": True}
    if args.context.strip():
        data["outreach_context"] = args.context.strip()
    return "/api/v1/ai-email-finder", data


def main(argv):
    path, data = request_data(argv)
    key = os.environ.get("GEOSCRAPER_API_KEY", "").strip()
    if not key or not key.isascii() or not key.isprintable():
        sys.exit("Set GEOSCRAPER_API_KEY in your shell, then restart your agent.")
    request = Request(
        "https://api.geoscraper.net" + path,
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"},
    )
    request.add_unredirected_header("X-Berserker-Token", key)
    try:
        with build_opener(NoRedirect()).open(request, timeout=90) as response:
            result = json.load(response)
    except HTTPError as exc:
        sys.exit(
            f"GeoScraper HTTP {exc.code}. Check your API key, plan and credit balance before retrying."
        )
    except (URLError, OSError, ValueError):
        sys.exit("No usable response. Check usage before repeating a paid request.")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
