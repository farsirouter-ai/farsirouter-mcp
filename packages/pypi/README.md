# farsirouter-mcp

<!-- mcp-name: ir.farsirouter/mcp -->

MCP server for [FarsiRouter](https://farsirouter.ir), a platform that gives Persian-speaking users the APIs of hundreds of AI models, many of them below the provider's official price, with payment in Toman.

This package is a small stdio bridge to the hosted server at `https://farsirouter.ir/mcp`. Use it with MCP clients that only start local servers. A client that accepts a remote HTTP server can use the address directly and does not need this package.

It needs Python 3.9 or newer and has no dependencies.

## Setup

```json
{
  "mcpServers": {
    "farsirouter": {
      "command": "uvx",
      "args": ["farsirouter-mcp"]
    }
  }
}
```

In Claude Code:

```bash
claude mcp add farsirouter -- uvx farsirouter-mcp
```

## Tools

| Tool | What it returns |
| --- | --- |
| `search_models` | Models by name, provider, kind, capability or price cap, with live prices |
| `get_model` | One model: price in USD and Toman, context window, capabilities, endpoint and a request example |
| `list_providers` | Every provider with its model count and biggest discount |
| `estimate_cost` | The cost of a workload on one model, in USD and Toman |
| `search_docs` | Docs pages matching a query, or the table of contents |
| `read_doc` | One docs page as Markdown |
| `get_balance` | The wallet balance of the key's account |

Every tool only reads. None sends a request to a model or spends wallet credit.

## API key

Only `get_balance` needs one. Create a key at [farsirouter.ir/keys](https://farsirouter.ir/keys) and set it as `FARSIROUTER_API_KEY` in the server's `env`. The bridge sends it only to `https://farsirouter.ir/mcp`.

## Links

- Documentation (Persian): https://farsirouter.ir/docs/integrations/mcp
- Source: https://github.com/farsirouter-ai/farsirouter-mcp
- Models and prices: https://farsirouter.ir/models

MIT license.
