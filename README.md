# QuantSignals plugins for Claude, Codex and Gemini CLI

This repository holds two plugins: **KATY** (`plugins/katy`, forecasts and charts) and **FST** (`plugins/fst`, FST's
read on a ticker). The same tools, skills and rules run in three places:

| Where | Install |
|---|---|
| Claude (Claude Code, the Claude app) | `/plugin marketplace add henryzhangpku/katy-claude-plugin`, then `/plugin install katy@quantsignals` or `/plugin install fst-agent@quantsignals` |
| Codex | `codex plugin marketplace add henryzhangpku/katy-claude-plugin`, then `/plugins` in Codex ([details](#codex)) |
| Gemini CLI | `gemini extensions install https://github.com/henryzhangpku/katy-claude-plugin` ([details](#gemini-cli)) |

## KATY for Claude

KATY's AI price forecast inside Claude: the range it expects by the path's end, the model path with its calibrated
±1σ / ±2σ band, its live call record when there is one, options IV (cheap / fair / rich) and the news, for US stocks,
ETFs and indices. It is the KATY chart and the KATY TradingView extension's panel, in a conversation.

**The chart.** In the Claude app (claude.ai, desktop, Cowork) the forecast comes with KATY's chart inline: the
candles, the forward path from the model's "now", the ±1σ / ±2σ band, the dashed backtest line and the path's direction, as the
extension draws it on TradingView. In Claude Code's terminal you get the numbers and as-of time.

**Read-only, information only, not personal investment advice.** No orders, no runs, no writes. Every tool is a read on QS Research's MCP server
(`https://research.quantsignals.xyz/mcp`).

## Use

```
/katy NVDA
/katy SPX day
/katy AMD
```

Or just ask: "what does Katy say about TSLA this week?", "are AMD options cheap?". The `katy-forecast` skill tells
Claude how to read and present the forecast (range first, caption, call record, index proxy, stale and unavailable cases).

## Install

```
/plugin marketplace add henryzhangpku/katy-claude-plugin
/plugin install katy@quantsignals
```

Then connect your QuantSignals account: run `/mcp`, pick **plugin:katy:qs-research**, and choose **Authenticate**. A
QuantSignals page opens; sign in with Discord, Google, Apple or email (the same account as the KATY app, FST and the
QS Discord) and press **Allow**. In the Claude app, connect **QS Research** under Settings → Connectors the same way.

- Historical chart data, backtest, track record, options IV and news are available. The current forecast and band
  are shown only when included in the signed-in account's existing access; otherwise they are marked unavailable.
- The connector does not offer subscription purchases, plan selection, or upgrades.

Read-only: it cannot place, change or cancel an order and changes nothing in your account. The My trades tools read your own closed trades and P&L only when you ask. Disconnect from `/mcp` or the connector settings.

## What's inside

```
.claude-plugin/marketplace.json                the "quantsignals" marketplace (this repo)
plugins/katy/.claude-plugin/plugin.json        the plugin manifest and the QS Research MCP server
plugins/katy/commands/katy.md                  /katy <symbol> [hour|day]
plugins/katy/skills/katy-forecast/SKILL.md     how to read and present a Katy forecast
plugins/*/plugin.json, plugins/*/mcp.json      the same plugins for Codex (Codex reads the same skills)
.agents/plugins/marketplace.json               the "quantsignals" marketplace for Codex
gemini-extension.json, GEMINI.md               the Gemini CLI extension "quantsignals" (KATY and FST together)
skills/, commands/*.toml                       Gemini copies of the plugins' skills and commands (generated)
scripts/sync_ports.py                          regenerates the Gemini copies; CI fails if they are stale
store/                                         directory listing copy and screenshots (not part of the plugin)
```

The Claude plugins are the source of truth. Edit `plugins/*/skills` and `plugins/*/commands`, run
`python3 scripts/sync_ports.py`, and bump `plugins/*/plugin.json` with `.claude-plugin/plugin.json` when you release.

The tools live in QS Research (`qs_research_katy_forecast`, `qs_research_options_iv`, `qs_research_news`, and for your own account `qs_research_my_trades` and `qs_research_my_pnl`). The band math matches the app and the extension.

**Your trades, FST vs manual.** Signed in, ask "review my Kalshi trades: FST vs manual, and the P&L of each". `qs_research_my_trades` lists your closed trades on the accounts you connected to QuantSignals (QS Brokerage paper and linked brokers' stocks and options, Kalshi event contracts and perps), each marked **fst** (QS automation opened it: FST's runner, a QS server job, the Kalshi app's AUTO), **manual** (you did) or **unknown** (older app builds recorded no screen). `qs_research_my_pnl` gives the P&L split by source and market, fees and (Kalshi perps) funding included. Your own records only, read-only: each read of your broker records carries a two-minute, single-use pass made from your own sign-in, so it can only ever read your account; trades are read live and kept in memory for five minutes, never stored. Public and eToro trade history is not included yet.

## Codex

```
codex plugin marketplace add henryzhangpku/katy-claude-plugin
```

Then start Codex, open `/plugins`, pick **KATY** or **FST** under QuantSignals and install it (or from the shell:
`codex plugin add katy@quantsignals`, `codex plugin add fst-agent@quantsignals`). Start a new session after installing.
Sign in when Codex asks for QS Research (KATY) or FST: a QuantSignals page opens; sign in and press **Allow**. `/mcp`
shows whether each server is connected.

There are no slash commands in Codex; just ask ("what does KATY say about NVDA?", "what would FST do on AMD?"). The
`katy-forecast` and `fst-read` skills are the same ones Claude uses. Codex is a terminal: you get the numbers and
as-of time (KATY) or the Open in FST link (FST), no inline card.

Older Codex without plugins: add the servers to `~/.codex/config.toml` and sign in with `codex mcp login qs-research`
(and `codex mcp login fst`):

```toml
[mcp_servers.qs-research]
url = "https://research.quantsignals.xyz/mcp"

[mcp_servers.fst]
url = "https://research.quantsignals.xyz/mcp/fst"
```

## Gemini CLI

```
gemini extensions install https://github.com/henryzhangpku/katy-claude-plugin
```

One extension, `quantsignals`, carries both KATY and FST: the two servers, the `katy-forecast` and `fst-read` skills
and the `/katy <symbol> [hour|day]` and `/fst <ticker>` commands. Sign in from Gemini CLI with `/mcp auth qs-research`
(KATY) and `/mcp auth fst` (FST): a QuantSignals page opens; sign in and press **Allow**. Update with
`gemini extensions update quantsignals`.

Results reflect the existing signed-in account access. KATY reports unavailable forecasts, and FST unavailable reads,
without purchase prompts.

## Documentation

https://research.quantsignals.xyz/claude

For self-hosted AI models and local tool-capable agents, see the [QS Local AI setup](local-ai/README.md).

## Privacy

The plugin sends the symbols you ask about and your sign-in token to research.quantsignals.xyz, nothing else. Signed in, the My trades tools read your own closed trades and P&L from the accounts you connected to QuantSignals, read-only, live at request time (held in memory for five minutes, never stored); they can only read your own account.
Privacy policy: https://quantsignals.xyz/privacy-policy

## Disclosure

Not personal investment advice: the same read goes to every user and does not consider anyone's own situation. QuantSignals is not paid by any company to promote the securities it covers; QuantSignals, its owner or staff may hold positions in securities KATY and FST cover.
