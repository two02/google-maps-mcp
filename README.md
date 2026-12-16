# GeoScraper · Google Maps MCP & Agent Skill

**Almost Free Google Maps Scraper + Decision-Maker Email Finder for B2B Outreach**

Find local businesses in Google Maps, research the people behind them, and draft a relevant first message. Use GeoScraper with Claude Code, Codex or another MCP client. You need a GeoScraper API key, not a Google Cloud project.

[Get an API key](https://www.geoscraper.net/dashboard/api) · [Pricing](https://www.geoscraper.net/pricing) · [Agent skill](skills/geoscraper/SKILL.md) · [Example prompts](examples/README.md) · [Client setup](integrations/README.md)

> **MCP vs. skill:** MCP connects your agent to live Maps tools. The skill includes a standalone REST client for Maps search and email discovery. Email discovery uses REST, not a native MCP tool.

## What does “almost free” mean?

New free accounts receive **5 trial credits once**. That covers two 2-credit Maps searches. The published pay-as-you-go rate is **$1 per 1,000 credits**. This is not an unlimited free service.

| Action | Cost |
| --- | --- |
| Check credits or read saved task results | Free |
| Search one Maps results page or make one live Maps lookup | 2 credits |
| Run the AI Email Finder on one business website | 3 credits |
| Start a bulk search | Normal task pricing, billed as pages are fetched |

Free accounts need purchased pay-as-you-go credits for the email finder; the trial alone does not cover it. Live Maps lookups use plan credits. API access is for free and subscription accounts, not lifetime plans. See [current prices](https://www.geoscraper.net/pricing) for details.

## Install the skill

Run one command from your project with Node.js and npm installed:

```sh
# Claude Code
npx skills add two02/google-maps-mcp --skill geoscraper -a claude-code

# Codex
npx skills add two02/google-maps-mcp --skill geoscraper -a codex
```

Alternatively, copy the **whole** [geoscraper folder](skills/geoscraper) into `~/.claude/skills/` or `~/.agents/skills/`. The skill provides instructions and a Python 3.10+ REST helper. Installing it does not configure MCP or grant access to your account.

### Set your API key

Generate a token under [Dashboard → API & MCP](https://www.geoscraper.net/dashboard/api). In Bash, run this and paste the token at the hidden prompt. Start your agent in the same shell. Repeat in each new shell, or use your secret manager.

```bash
read -rsp 'GeoScraper API key: ' GEOSCRAPER_API_KEY && export GEOSCRAPER_API_KEY; printf '\n'
```

Never paste a key into a prompt, a public issue or a committed configuration file.

### Connect the hosted MCP server

Choose the command for your client. The environment variable reference in the Claude command is intentionally single-quoted.

```sh
claude mcp add --transport http --scope user geoscraper https://api.geoscraper.net/mcp --header 'Authorization: Bearer ${GEOSCRAPER_API_KEY}'
```

```sh
codex mcp add geoscraper --url https://api.geoscraper.net/mcp --bearer-token-env-var GEOSCRAPER_API_KEY
```

Restart the client and ask it to call `get_credits` without running a search. See [Cursor, Windsurf, VS Code and troubleshooting](integrations/README.md).

## Try it

**Claude Code**

```text
/geoscraper Find independent dental clinics in Manchester, UK. Spend at most 2 credits. Show five names, websites, phone numbers and ratings. Do not run email lookups yet.
```

**Codex**

```text
$geoscraper Research the business website I provide. Use one email lookup, up to 3 credits. I sell appointment scheduling software. Identify a possible decision-maker, show the evidence for their role, and draft an opening line. Do not send email.
```

## Decision-maker email finder and outreach

Start with a business website from a Maps result. The AI Email Finder can return public business emails, people, roles and outreach signals where available. Supply a short description of what you sell to tailor talking points. A general inbox is not a verified personal contact. Results are not guaranteed, and this integration does **not** send messages.

From a clone of this repository, use the included helper without any Python package installation:

```bash
python3 skills/geoscraper/scripts/geoscraper.py credits
python3 skills/geoscraper/scripts/geoscraper.py search 'dental clinics' 'Manchester, UK'
# Replace the sample domain with an approved business website.
python3 skills/geoscraper/scripts/geoscraper.py email https://example.com --context 'Appointment scheduling software for dental clinics'
```

The helper calls `POST /user/usage`, `POST /google/map/results` and `POST /api/v1/ai-email-finder` on `https://api.geoscraper.net`. Each paid command makes one request, with no automatic retry. Use contact information responsibly and comply with applicable privacy and outreach rules.

## MCP tools

| Purpose | Tools |
| --- | --- |
| Account | `get_credits` |
| Search and location | `search_places`, `resolve_location`, `get_place` |
| Business research | `get_reviews`, `get_posts`, `get_questions`, `get_services` |
| Routes | `get_directions` |
| Bulk scraping and exports | `start_bulk_search`, `get_task_status`, `get_task_records` |
| Optional provider-backed tools | `get_place_photos`, `get_contributor_reviews`, `get_traffic`, `get_weather`, `get_air_quality` |

Check the connected server's `tools/list` for availability. This repository distributes client instructions, a skill, and a [remote server manifest](server.json), not the hosted backend. The [MIT license](LICENSE) applies to the repository files, not the service or third-party data. GeoScraper is independent of Google.
