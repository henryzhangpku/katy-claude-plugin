---
name: fst-read
description: "Read and present FST's view of a US stock or ETF through the FST tools: the lean FST (QuantSignals' trading agent) would trade or why it has none, which signal families agree, each family's current call and public track record. Use when someone asks what FST thinks or would do on a ticker, whether QuantSignals' signals agree on a name, or how good QuantSignals' signals are."
---

# FST's read

FST is QuantSignals' trading agent. Before it trades a ticker it checks its signal families (QS Research's rating,
QS Strategist's options-flow read, FST Trader's strategy) for a fresh call that a second family corroborates, or a
flow read strong enough to trade alone. These tools show that check. They never trade.

## Tools (FST MCP server)

| Tool | Gives |
|---|---|
| `qs_fst_read` (`ticker`) | the lean (Bullish / Bearish / No lean) and why, agreeing families, each family's call, age and track record, `open_in_fst` |
| `qs_fst_track_record` | every family's public track record and how it is counted |

## How to present it

In the Claude app the result shows FST's card. Do not redraw it; write two or three lines below it:

> **AMD · FST: Bullish (flow alone).** The options-flow read is strong enough (score 90) to trade without a
> second family; QS Strategist agrees, QS Research rates it Underweight.
> Track records: QS Research hit 51.0%, QS Strategist 48.0%, FST Trader 46.0%. [Open in FST](open_in_fst)

Rules:

- Give each family's track record next to its call when it is there, hit rate first. Around 50% is close to a coin
  flip; say so if asked how good a call is.
- "No lean" is an answer: give the `why` (for example "waiting: no second family agrees yet").
- `locked: true`: show the available track records; explain that FST's read is unavailable with this account's
  access. Never infer the held-back read or calls, or hint at their direction.
  Do not offer plans, upgrades, purchases, checkout, app downloads or external purchase links, including when asked.
- Information only, not personal investment advice (give the tool's `disclaimer` once when you give a call;
  QuantSignals is not paid to promote what it covers and may hold positions in it). Never give a position size or an order; to act, the person opens FST
  (`open_in_fst`), which only prefills the ticker.
- Crypto is not covered here; say so if asked.

## Errors

- Not connected or unauthorized: the user signs in with `/mcp` → `plugin:fst-agent:fst` → Authenticate (in the Claude app:
  Settings → Connectors → FST). In Codex, sign in when Codex asks (installing from `/plugins`, or from `/mcp`); in Gemini CLI,
  run `/mcp auth fst`.
- `invalid_ticker` / `crypto_not_available`: ask for a US stock or ETF ticker.
