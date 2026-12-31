# FST for Claude

FST's read inside Claude: ask what FST, QuantSignals' trading agent, makes of a US stock or ETF. Claude shows FST's
card: the lean FST would trade (bullish or bearish, or no lean and why), which signal families agree, each family's
current call with its age (QS Research, QS Strategist, FST Trader), each family's public track record (hit rate,
average win and loss, expectancy, n, window), and an Open in FST link. It is the FST Agent Chrome extension's panel,
in a conversation.

**Read-only, information only, not personal investment advice.** Claude never places an order; Open in FST names the ticker
only and prefills `/trade <ticker>` in FST.

## Use

```
/fst AMD
/fst NVDA
```

Or ask: "what's FST's read on TSLA?", "how good are QuantSignals' signals?".

## Install

```
/plugin marketplace add henryzhangpku/katy-claude-plugin
/plugin install fst-agent@quantsignals
```

Then `/mcp` → `plugin:fst-agent:fst` → Authenticate, and sign in with your QuantSignals account (Discord, Google, Apple or
email).

- Every signal family's public track record is available. FST's read and each family's current call are shown only when
  included in the signed-in account's existing access; otherwise the read is marked unavailable.
- The connector does not offer subscription purchases, plan selection, or upgrades.

## Documentation

https://research.quantsignals.xyz/claude/fst

## Privacy

The plugin sends the tickers you ask about and your sign-in token to research.quantsignals.xyz, nothing else.
Privacy policy: https://quantsignals.xyz/privacy-policy

## Disclosure

Not personal investment advice: the same read goes to every user and does not consider anyone's own situation. QuantSignals is not paid by any company to promote the securities it covers; QuantSignals, its owner or staff may hold positions in securities KATY and FST cover.
