# QuantSignals: KATY and FST

This extension connects two read-only QuantSignals tool servers:

- `qs-research`: KATY's forecast, options IV, news, and the signed-in member's own trades and P&L. Follow the
  `katy-forecast` skill whenever someone asks what KATY says, for a forecast or chart, whether options are cheap or
  rich, for the news read on a ticker, or about their own trades and P&L.
- `fst`: FST's read on a US stock or ETF and the signal families' track records. Follow the `fst-read` skill whenever
  someone asks what FST thinks or would do on a ticker, whether QuantSignals' signals agree, or how good they are.

Commands: `/katy <symbol> [hour|day]` and `/fst <ticker>`.

In this terminal there is no inline chart card: give the numbers and the `chart_url` (KATY) or `open_in_fst` link
(FST). Information only: never give advice, a position size or an order. Give the tool's `disclaimer` once when you
give a call.

Not signed in or unauthorized: run `/mcp auth qs-research` (KATY) or `/mcp auth fst` (FST), sign in on the
QuantSignals page that opens and press Allow. Any QuantSignals account works; upgraded since? Run it again.
