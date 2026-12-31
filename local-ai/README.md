# QS Local AI connector — KATY and FST

Bring QuantSignals research into a local tool-capable AI agent without changing its model. KATY and FST already provide remote Model Context Protocol (MCP) servers; the local agent is the MCP client. The model can run on your own computer using a compatible runtime. QS remains an online service: the symbols and tool arguments you request travel to QS, and returned research is passed back to your agent. It is not an offline market-data feed.

## 1. Connect an agent with built-in MCP OAuth

In your agent's external MCP server settings, add either or both endpoints using **Streamable HTTP**:

| Server | URL | Purpose |
| --- | --- | --- |
| KATY (QS Research) | `https://research.quantsignals.xyz/mcp` | Published forecast, options IV and news |
| FST | `https://research.quantsignals.xyz/mcp/fst` | FST's read and signal-family track records |

Use [mcp-servers.json](mcp-servers.json) as a template, adapting the JSON keys to your host's configuration format. Your client must support remote MCP OAuth with dynamic client registration and PKCE S256, not just plain HTTP or an OpenAI-style inference API. Authenticate separately for each connection when prompted: the QS sign-in page opens in a browser, and you approve access to your own account. Existing account entitlements apply; no separate model-specific key is needed. Do not use a QS internal service key, send login credentials to a model, or paste access tokens into prompts or shared configuration files.

For a local model, enable tool/function calling in your chosen inference runtime and select a tool-using agent. The runtime provides the model; the agent handles MCP and executes approved tool calls. For example, NVIDIA documents the client-mediated [MCP tool-calling pattern](https://docs.nvidia.com/nim/large-language-models/advanced-use-cases/tool-calling-and-mcp) for Nemotron-compatible deployments. Ollama, LM Studio, vLLM or other runtimes can be used if the particular model and host support tool calls. No specific model or runtime is certified by this guide.

## 2. OpenJarvis (stdio and browser sign-in)

The upstream [OpenJarvis external MCP configuration](https://open-jarvis.github.io/OpenJarvis/user-guide/mcp-external-servers/) documents Streamable HTTP with a static bearer token, or a locally launched stdio server. If your installed agent does not handle remote OAuth itself, use an OAuth-capable stdio bridge. An optional third-party bridge, [mcp-remote](https://github.com/punkpeye/mcp-remote), implements this pattern. Review the package and its release before installing it; the following is a pinned example (Node.js/npm required):

```sh
npm install -g mcp-remote@0.21.1
```

1. Put [openjarvis-servers.json](openjarvis-servers.json) next to your OpenJarvis `config.toml` (usually `~/.openjarvis/config.toml`); keep any other existing server entries if you already have some. Ensure `mcp-remote` is on the agent process's PATH, or set each `command` to the installed absolute executable path.
2. Merge these settings into the existing `[tools.mcp]` section; don't replace unrelated settings:

   ```toml
   [tools.mcp]
   enabled = true
   servers = "openjarvis-servers.json"
   ```

3. Start the agent in an interactive desktop session with a tool-using agent and a local tool-capable model. The bridge opens a browser for QS OAuth approval. Allow the loopback callback to complete; if the agent has a shorter startup timeout than the sign-in, finish authorizing and restart the agent discovery. Do not expose the callback or credentials over the LAN. The bridge caches credentials locally; protect the OS account and token cache.
4. The `include_tools` lists expose only market-research reads by default. If an agent has its own tool allowlist, enable these names there as well. If your OpenJarvis fork's config differs, consult its documentation.

For another stdio-capable agent (including a custom Ultron implementation), adapt [stdio-servers.json](stdio-servers.json) to its MCP configuration. It uses the same bridge and excludes personal trade/P&L tools by default. Prefer native OAuth where supported. This is not a dedicated Ultron plugin; different projects with that name can have different host APIs.

## 3. Try it

Ask your agent to use the connected tools, for example:

- "Show KATY's current published NVDA hourly path, range and as-of time." (`qs_research_katy_forecast`)
- "Read NVDA options IV and recent news from QS." (`qs_research_options_iv`, `qs_research_news`)
- "What is FST's read on AMD, and which signal families agree?" (`qs_fst_read`)
- "Show FST's signal-family track records." (`qs_fst_track_record`)

Tool names may be prefixed by the host. Confirm that the agent really invokes a tool and shows its returned as-of time. If the server returns locked, stale or unavailable, report that state rather than inventing an answer. These are informational read tools, not personal investment advice. The OAuth connector cannot place trades, start trading sessions or generate a new forecast.

The KATY and FST OAuth surface also provides signed-in account-scoped trade/P&L reads on the KATY endpoint (`qs_research_my_trades`, `qs_research_my_pnl`). Only include these if explicitly needed and protect any local agent history or logs containing account data. The default OpenJarvis and stdio examples do not enable these. The generic native HTTP template relies on the host's tool permission settings.

## 4. Troubleshooting and checks

- **401:** connect/sign in again using the host's OAuth flow; never workaround with an internal API key.
- **No tools:** confirm MCP discovery and the host/model's tool-calling support; basic chat/inference alone is not sufficient.
- **No chart:** a text-only agent may receive data and a chart link but not render the MCP Apps card.
- **Sign-in callback:** browser and bridge should run on the same local machine. Check the agent and bridge compatibility if a fork cannot complete OAuth. Never disable TLS verification.
- **Offline:** local inference can be offline, but live QS tools need HTTPS network access.

From this directory, `python3 check.py` validates the templates against the repository's existing server manifests. `python3 check.py --online` also verifies public OAuth discovery and the expected unauthenticated 401 challenges for both endpoints. It never signs in, registers an OAuth client, obtains a token, calls a research tool, or accesses account data. Full interactive sign-in and model-specific tool-call behavior must be verified on the user's chosen agent/runtime.
