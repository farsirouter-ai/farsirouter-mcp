# Installing the FarsiRouter MCP server in Cline

This is a hosted MCP server at `https://farsirouter.ir/mcp`. There is nothing to clone, build or run on the machine. Six of its seven tools need no API key or account.

## Add the server

Open the MCP settings file. In the Cline panel, click the MCP Servers icon, open the Configure tab and click Configure MCP Servers.

Add this entry under `mcpServers` and keep any servers already in the file:

```json
{
  "mcpServers": {
    "farsirouter": {
      "type": "streamableHttp",
      "url": "https://farsirouter.ir/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Set `type` to `streamableHttp`. Without it Cline assumes the older SSE transport.

The Remote Servers tab does the same thing without editing JSON: enter `farsirouter` as the name, `https://farsirouter.ir/mcp` as the URL, and pick Streamable HTTP.

## Check that it works

Once saved, the server lists seven tools: `search_models`, `get_model`, `list_providers`, `estimate_cost`, `search_docs`, `read_doc` and `get_balance`. A good first call is `list_providers`, which takes no arguments.

Every tool only reads. None sends a request to a model or spends wallet credit.

## Optional: wallet balance

Only `get_balance` needs a FarsiRouter API key. If the user wants it, ask them to create a key at https://farsirouter.ir/keys and add it to the entry:

```json
"headers": {
  "Authorization": "Bearer sk-fr-live-..."
}
```

Leave `headers` out otherwise. The other six tools work without it.
