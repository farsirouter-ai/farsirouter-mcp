# FarsiRouter MCP server

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-farsirouter-ai-farsirouter-mcp-1ad3327c/badge.svg)](https://www.tensorblock.co/mcp/servers/github-farsirouter-ai-farsirouter-mcp-1ad3327c)

A remote [Model Context Protocol](https://modelcontextprotocol.io) server for [FarsiRouter](https://farsirouter.ir), a platform that gives Persian-speaking users the APIs of hundreds of AI models, many of them below the provider's official price, with payment in Toman.

Connect it to an AI tool and the assistant can find the exact model id, read the live price in USD and Toman, work out what a workload costs, and pull setup guides from the FarsiRouter docs.

```
https://farsirouter.ir/mcp
```

The server is hosted, so there is nothing to install. Transport: Streamable HTTP. Every tool only reads; none sends a request to a model or spends wallet credit.

## Tools

| Tool | What it returns | API key |
| --- | --- | --- |
| `search_models` | Callable models by name, provider, kind, capability or price cap, with live prices; sorted by use, price, discount, context window or date | No |
| `get_model` | One model: price in USD and Toman, the official price when FarsiRouter is below it, context window, capabilities, the endpoint with a request example, and a cheaper alternative | No |
| `list_providers` | Every provider with its model count and biggest discount | No |
| `estimate_cost` | The cost of a workload on one model, in USD and Toman | No |
| `search_docs` | Docs pages matching a query, or the table of contents | No |
| `read_doc` | One docs page as Markdown | No |
| `get_balance` | The available wallet balance of the key's account | Yes |

## Connect

### Claude Code

```bash
claude mcp add --transport http farsirouter https://farsirouter.ir/mcp
```

Or install the [FarsiRouter plugin](https://github.com/farsirouter-ai/farsirouter-skills), which adds this server together with three skills.

### Cursor

`~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "farsirouter": {
      "url": "https://farsirouter.ir/mcp"
    }
  }
}
```

### VS Code

`.vscode/mcp.json`:

```json
{
  "servers": {
    "farsirouter": {
      "type": "http",
      "url": "https://farsirouter.ir/mcp"
    }
  }
}
```

### Cline

Add this to the Cline MCP settings file; [llms-install.md](llms-install.md) has the steps.

```json
{
  "mcpServers": {
    "farsirouter": {
      "type": "streamableHttp",
      "url": "https://farsirouter.ir/mcp"
    }
  }
}
```

### Gemini CLI

```bash
gemini mcp add --transport http farsirouter https://farsirouter.ir/mcp
```

### Claude (web and desktop)

Settings, Connectors, add a custom connector, and enter the address above.

Any other client that accepts a remote HTTP MCP server works with the same address.

### Clients that only start local servers

The [npm](https://www.npmjs.com/package/farsirouter-mcp) and [PyPI](https://pypi.org/project/farsirouter-mcp/) packages `farsirouter-mcp` run a small stdio bridge to the same hosted server.

```json
{
  "mcpServers": {
    "farsirouter": {
      "command": "npx",
      "args": ["-y", "farsirouter-mcp"]
    }
  }
}
```

With Python, use `"command": "uvx"` and `"args": ["farsirouter-mcp"]`. For the wallet balance, set `FARSIROUTER_API_KEY` in the server's `env`.

## Wallet balance

`get_balance` needs a FarsiRouter API key in the `Authorization` header of the server configuration. Create a separate key for it at [farsirouter.ir/keys](https://farsirouter.ir/keys).

```bash
claude mcp add --transport http farsirouter https://farsirouter.ir/mcp \
  --header "Authorization: Bearer sk-fr-live-..."
```

```json
{
  "mcpServers": {
    "farsirouter": {
      "url": "https://farsirouter.ir/mcp",
      "headers": {
        "Authorization": "Bearer sk-fr-live-..."
      }
    }
  }
}
```

Do not commit a file that holds the key. A key that is limited to certain models, providers, endpoints or a budget cannot read the balance.

## Example questions

- Which is the cheapest text model with tool calling?
- What does `claude-sonnet-4.6` cost per million tokens, in Toman?
- What would 5,000 requests a day with 2,000 input and 500 output tokens cost per month?
- How do I connect Cursor to FarsiRouter?
- How much credit is left in my wallet?

## Limits

- 120 requests per minute from one address; more returns 429.
- Prices are the ones on [farsirouter.ir/models](https://farsirouter.ir/models) and change when they change there. Every answer includes the USD to Toman rate it used.
- Docs pages are written in Persian. Tool, endpoint and model names are English, so English search terms work.
- The server answers `POST` only. Opening the address in a browser returns 405.

## Registry

[`server.json`](server.json) is the entry for the [official MCP registry](https://registry.modelcontextprotocol.io) under the name `ir.farsirouter/mcp`.

## Links

- Website: https://farsirouter.ir
- Documentation (Persian): https://farsirouter.ir/docs/integrations/mcp
- Skills and Claude Code plugin: https://github.com/farsirouter-ai/farsirouter-skills
- npm: https://www.npmjs.com/package/farsirouter-mcp
- PyPI: https://pypi.org/project/farsirouter-mcp/
- CLI: https://github.com/FarsiRouter/farsirouter-cli

## License

MIT for the contents of this repository. The server itself runs as part of farsirouter.ir.
