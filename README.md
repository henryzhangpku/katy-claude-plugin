# KATY for Claude

KATY's AI price forecast inside Claude: the call, the model path with its calibrated ±1σ / ±2σ band, the live hit rate
of the published call, options IV (cheap / fair / rich) and the news, for US stocks, ETFs, indices, major crypto
pairs, forex and CME futures. It is the [KATY app](https://apps.apple.com/us/app/katy-charts-that-forecast/id6743690109)'s
chart and the KATY TradingView extension's panel, in a conversation.

**The chart.** In the Claude app (claude.ai, desktop, Cowork) the forecast comes with KATY's chart inline: the
candles, the forward path from the model's "now", the ±1σ / ±2σ band, the dashed backtest line and the call, as the
extension draws it on TradingView. In Claude Code's terminal you get the numbers and a link to the full chart.

**Read-only.** No orders, no runs, no writes. Every tool is a read on QS Research's MCP server
(`https://research.quantsignals.xyz/mcp`).

## Use

```
/katy NVDA
/katy SPX day
/katy BTCUSDT
/katy ES1! levels
```

Or just ask: "what does Katy say about TSLA this week?", "are AMD options cheap?". The `katy-forecast` skill tells
Claude how to read and present the forecast (caption, hit rate, index proxy, stale and unavailable cases).

## Install

```
/plugin marketplace add henryzhangpku/katy-claude-plugin
/plugin install katy@quantsignals
```

Claude asks for your **QS Research token** (starts `qsm_`) on install and keeps it in the system keychain. Change it
later with `claude plugin configure katy`. Forecasts are a paid surface: the token is issued to KATY Premium and
QuantSignals Premium/Gold members.

## What's inside

```
.claude-plugin/plugin.json       manifest, the token option, the QS Research MCP server
.claude-plugin/marketplace.json  the "quantsignals" marketplace (this repo)
commands/katy.md                 /katy <symbol> [hour|day] [levels]
skills/katy-forecast/SKILL.md    how to read and present a Katy forecast
```

The tools live in QS Research (`qs_research_katy_forecast`, `qs_research_options_iv`, `qs_research_news`, plus the
existing GEX and dark-pool level tools). The band math matches the app and the extension.

## Privacy

The plugin sends the symbols you ask about and your token to research.quantsignals.xyz, nothing else.
Privacy policy: https://quantsignals.xyz/privacy-policy
