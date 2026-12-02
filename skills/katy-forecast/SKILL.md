---
name: katy-forecast
description: Read and present KATY's AI price forecast for a stock, ETF, index, crypto pair, forex pair or CME future through the QS Research tools, the way the KATY app and its TradingView extension show it. Use when someone asks what Katy says, for a Katy forecast or chart, where a ticker is heading according to Katy or QuantSignals, whether options on a name are cheap or rich, or for Katy's news read on a ticker.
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
| `qs_research_gex_snapshot`, `qs_research_dark_pool_levels` (`ticker`) | key levels: call wall, put wall, big dark-pool prints |

Call the independent tools in parallel. Symbols: `BTCUSDT` and `BINANCE:BTCUSDT` mean `BTCUSD`; `ES1!` means `/ES`;
`US500` means `SPX`. A bare `ES` is the stock (Eversource), not the future.

## How to present it

In the Claude app the tool result also shows KATY's chart card inline (candles, path, band, backtest). Do not draw
a second chart or an artifact for the same forecast; write the short read below it. In a terminal, give the
numbers and the `chart_url`.

Lead with one line, then a compact block. Example shape:

> **NVDA, hourly · NEUTRAL, −0.05% to 156.30 by Wed 4:00 AM PT**
> Band at the end: 148.22 – 164.38 (±1σ), 132.02 – 180.58 (±2σ)
> Path range: up to −0.05%, down to −1.94% · live hit rate 48.5% (n=9,792)
> As of Tue 4:30 PM PT · *model path, not a price target* · [chart](https://research.quantsignals.xyz/katy-chart/NVDA)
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
- `available: false`: give `status.message` and the chart link. Do not invent a forecast.
- `locked: true` (a free account): show what is there (track record, backtest, as-of) and say today's call is for
  KATY Premium and QS Premium/Gold members. Offer the `teaser` links once, plainly: the KATY app (`katy_app`), the QS
  Discord (`discord`), plans (`plans`). Never guess the held-back call or hint at its direction.
- `band_at_end` null: say there is not enough backtest to draw a band. Never make one up.
- Options IV: give the server's verdict and its note as they are. A null verdict means no answer, not "fair".
- News never changes the forecast. If a fresh, material company headline points against the call, say
  "chart and news disagree" and leave it there. Do not combine them into a score.
- Never give advice, a position size or an order. To trade, point to the QS FST app.

## Errors

- Not connected or unauthorized: the user signs in with `/mcp` → plugin:katy:qs-research → Authenticate (in the
  Claude app: Settings → Connectors → QS Research). Any QuantSignals account works; a free one is enough to start.
- `daily_only`: VIX-family indices have daily forecasts only. Ask again with `day`.
- `unsupported_futures_root`: Katy covers ES, MES, NQ, MNQ, YM, MYM, RTY, M2K, CL, MCL, NG, GC, MGC, SI, ZN, ZB, 6E and 6J.
