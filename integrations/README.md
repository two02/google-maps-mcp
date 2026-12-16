# Connect your agent

Use a GeoScraper key from [Dashboard → API & MCP](https://www.geoscraper.net/dashboard/api). Set `GEOSCRAPER_API_KEY` in the environment inherited by your client. A terminal export may not reach an editor opened from a desktop launcher.

## Claude Code and Codex

Follow the [installation commands](../README.md#install-the-skill). `claude mcp list` and `codex mcp list` show configured servers. Confirm connectivity by asking the agent to call `get_credits`. The skill is optional for MCP. The [Python REST helper](../skills/geoscraper/scripts/geoscraper.py) works independently of MCP for search, balance and email lookups.

## Cursor

Add the following entry to your user MCP settings (`~/.cursor/mcp.json`). Merge it with any existing servers rather than replacing them.

```json
{
  "mcpServers": {
    "geoscraper": {
      "url": "https://api.geoscraper.net/mcp",
      "headers": { "Authorization": "Bearer ${env:GEOSCRAPER_API_KEY}" }
    }
  }
}
```

## VS Code

Run **MCP: Open User Configuration** and merge this server into `mcp.json`:

```json
{
  "servers": {
    "geoscraper": {
      "type": "http",
      "url": "https://api.geoscraper.net/mcp",
      "headers": { "Authorization": "Bearer ${env:GEOSCRAPER_API_KEY}" }
    }
  }
}
```

## Windsurf and other clients

Choose a remote Streamable HTTP server. Set the URL to `https://api.geoscraper.net/mcp`, and use the client's secret storage to supply the `X-Berserker-Token` header with your GeoScraper key. Alternatively, use `Authorization: Bearer <key>`. Never place a credential in the URL. Client support for environment interpolation varies.

## Troubleshooting

- **401:** Check the key and restart the client from the shell with the variable set. Do not use a Firebase sign-in token.
- **403:** Check account eligibility, available credits and whether the client sends an unsupported browser origin.
- **404 on MCP POST:** The hosted endpoint may not be deployed. Use the REST helper for supported actions. Do not retry a paid request if its outcome is unknown.
- **405 on GET:** A browser visit is not an MCP handshake. Use a Streamable HTTP client.
- **Tool missing:** Check the available tools on the connected server. The email finder uses REST; other optional tools depend on server configuration.
