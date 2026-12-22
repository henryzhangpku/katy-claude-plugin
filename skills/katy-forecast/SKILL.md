---
name: katy-forecast
description: "Read and present KATY's AI price forecast for a US stock, ETF or index through the QS Research tools, the way the KATY app and its TradingView extension show it. Use when someone asks what Katy says, for a Katy forecast or chart, where a ticker is heading according to Katy or QuantSignals, whether options on a name are cheap or rich, or for Katy's news read on a ticker."
---

# KATY forecast

KATY is QuantSignals' price-forecast model. Every hour (and daily) it publishes, per symbol, a forward **model
path** with a call (BUY / SELL / NEUTRAL) and an expected move. This plugin reads the published forecast; it never
starts a run and never trades.

## Tools (QS Research MCP server)

| Tool | Gives |
|---|---|
| `qs_research_katy_forecast` (`symbol`, `timeframe` hour/day, `path_points`) | the panel: call, path end, band, hit rate, as-of |
| `qs_research_options_iv` (`symbol`) | options cheap / fair / rich: IV vs realized vol, expiry, DTE |
| `qs_research_news` (`symbol`, `days`, `limit`) | headlines read for holders (good / bad / unclear), ranked by impact |
| `qs_research_my_trades` (`since`, `until`, `market`, `source`, `venue`, `limit`) | the signed-in member's own closed trades, each marked fst / manual / unknown |
| `qs_research_my_pnl` (`since`, `until`, `market`, `venue`) | their P&L split by source (FST vs manual) and market |

Call the independent tools in parallel. Coverage: US stocks, ETFs and indices (`SPX` is read through SPY and drawn on
the index's scale). Crypto and futures are not available here; say so if asked.

## How to present it

In the Claude app the tool result also shows KATY's chart card inline (candles, path, band, backtest). Do not draw
a second chart or an artifact for the same forecast; write the short read below it. In a terminal, give the
numbers and as-of time.

Lead with one line, then a compact block. Example shape:

> **NVDA, hourly · NEUTRAL, −0.05% to 156.30 by Wed 4:00 AM PT**
> Band at the end: 148.22 – 164.38 (±1σ), 132.02 – 180.58 (±2σ)
> Path range: up to −0.05%, down to −1.94% · live hit rate 48.5% (n=9,792)
> As of Tue 4:30 PM PT · *model path, not a price target*
> Options: FAIR, IV 41% vs RV 38%, Dec 19 (18d)
> News: ▲ / ▼ / ◆ top three headlines, one line each

Rules, from the KATY app and extension:

- Always show the caption **"model path, not a price target"** and the live hit rate when `track_record` is present.
  Do not round the hit rate up into a claim of accuracy. Around 50% means the call is close to a coin flip.
  Say so if asked how good it is.
- Times in the user's local time zone (Pacific if unknown). Give `as_of`; if `staleness` says stale, say the forecast
  is older than the last bars.
- `proxied: true`: say the index is read through its ETF (`index_proxy.note`). The numbers are already on the
  index's scale.
- `available: false`: give `status.message`. Do not invent a forecast.
- `locked: true`: show the available historical chart, backtest, track record and as-of time; explain that the
  current forecast is unavailable with this account's access. Never infer the held-back call or its direction.
  Do not offer plans, upgrades, purchases, checkout, app downloads or external purchase links, including when asked.
- `band_at_end` null: say there is not enough backtest to draw a band. Never make one up.
- Options IV: give the server's verdict and its note as they are. A null verdict means no answer, not "fair".
- News never changes the forecast. If a fresh, material company headline points against the call, say
  "chart and news disagree" and leave it there. Do not combine them into a score.
- Information only, not personal investment advice (give the tool's `disclaimer` once when you give a call;
  QuantSignals is not paid to promote what it covers and may hold positions in it). Never give advice, a position size or
  an order.

## Your own trades (My trades, My P&L)

Use these only when the person asks about their own trades or P&L. They read that person's records, read-only.

- `status: "loading"`: say the first read takes a little longer and ask again after `retry_after_seconds`. Do not
  report it as "no trades".
- A `message` in the result (no broker connected): explain only that no connected account data is available; do not direct people to a trading or purchasing flow. Do not present FST's own public
  record as the person's trades.
- Read `coverage` and `notes` before summarising: say which accounts are included and which are not (some linked
  brokers' history is not readable yet). Never fill a gap with a guess.
- Sources: **fst** means QuantSignals' automation opened it, **manual** means the person did, **unknown** means the
  app recorded no source. Fees and funding are included where the result says so; say when a figure is estimated.
- Report what happened. Do not judge the person's trading, suggest a next trade or project the P&L forward.

## Errors

- Not connected or unauthorized: the user signs in with `/mcp` → plugin:katy:qs-research → Authenticate (in the
  Claude app: Settings → Connectors → QS Research). In Codex, sign in when Codex asks (installing from
  `/plugins`, or from `/mcp`); in Gemini CLI, run `/mcp auth qs-research`. Any QuantSignals account works; a free
  one is enough to start.
- `crypto_not_available` or `futures_unavailable`: say plainly it covers US stocks, ETFs and indices here.
