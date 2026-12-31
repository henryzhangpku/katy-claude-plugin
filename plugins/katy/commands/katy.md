---
description: KATY's forecast for a US stock, ETF or index, with KATY's chart (range, path, band, call record, IV, news)
argument-hint: <symbol> [hour|day]
---

Show KATY's read for: $ARGUMENTS

Follow the `katy-forecast` skill. In short:

1. The first word is the symbol (NVDA, SPY, SPX, NASDAQ:AAPL...). `day` asks for the daily forecast; otherwise use
   hourly.
2. Call these QS Research tools in one go (in parallel):
   - `qs_research_katy_forecast` with `symbol` and `timeframe`
   - `qs_research_options_iv` with the symbol (stocks and ETFs)
   - `qs_research_news` with the symbol, `days` 3, `limit` 5
3. Present it as the skill describes. Information only: no advice, no order, no position size.

End with the tool's `disclaimer` line: not personal investment advice; QuantSignals is not paid to promote
what it covers and may hold positions in it.
