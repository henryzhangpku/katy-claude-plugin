---
description: KATY's forecast for a symbol, as the KATY chart panel shows it (call, path, band, hit rate, IV, news)
argument-hint: <symbol> [hour|day] [levels]
---

Show KATY's read for: $ARGUMENTS

Follow the `katy-forecast` skill. In short:

1. The first word is the symbol (NVDA, SPX, BTCUSD, /ES, ES1!, NASDAQ:AAPL...). `day` asks for the daily
   forecast; otherwise use hourly. `levels` adds the key levels.
2. Call these QS Research tools in one go (in parallel):
   - `qs_research_katy_forecast` with `symbol` and `timeframe`
   - `qs_research_options_iv` with the symbol (stocks and ETFs only; skip for crypto, futures, forex)
   - `qs_research_news` with the symbol, `days` 3, `limit` 5
   - with `levels`: `qs_research_gex_snapshot` (`ticker`, `sort` "abs", `limit` 12) and
     `qs_research_dark_pool_levels` (`ticker`, `limit` 5)
3. Present it as the panel described in the skill. No advice, no order, no position size.
