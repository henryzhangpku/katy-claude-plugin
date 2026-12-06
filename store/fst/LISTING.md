# Claude directory submission: FST

Same two-part shape as KATY: the **FST connector** first, then the **FST plugin bundle** (this repo, path
`plugins/fst`), paired.

## Connector

| Field | Value |
|---|---|
| Server URL | `https://research.quantsignals.xyz/mcp/fst` |
| Name | FST: QuantSignals' trading agent |
| Slug | `fst` |
| One-liner | FST's read on any US stock or ETF: the lean it would trade, each signal family's call and track record, and a link into FST. Read-only. |
| Categories | Financial Services · Data & Analytics |
| Documentation | https://research.quantsignals.xyz/claude/fst |
| Support | https://discord.gg/quantsignals |
| Privacy policy | https://quantsignals.xyz/privacy-policy |
| Icon URL | https://raw.githubusercontent.com/henryzhangpku/katy-claude-plugin/main/plugins/fst/.claude-plugin/icon.png |
| Auth | OAuth 2.1, dynamic client registration (detected) |
| Use cases | Read only |

**Description**

> FST is QuantSignals' trading agent. Connect your QuantSignals account and ask Claude what FST makes of any US stock
> or ETF. Claude shows FST's card: the lean FST would trade (bullish or bearish, or no lean and the reason, such as
> waiting for a second signal family to agree), which families agree, each family's current call and its age (QS
> Research's rating, QS Strategist's options-flow read, FST Trader's options strategy), and each family's live public
> track record since mid-2026: hit rate, average win and loss, expectancy, n and window, measured on the next day's
> move before trading costs.
>
> Two read-only tools:
> • FST's read on a ticker, with the card.
> • Signal track records: every family's public record and how it is counted.
>
> Sign in with Discord, Google, Apple or email. A free account sees the track records; QS Premium and Gold members
> also see FST's read and every family's call. Nothing here places, changes or cancels an order; Open in FST only names
> the ticker.
>
> Not personal investment advice: the same read goes to every user and does not consider anyone's own situation. QuantSignals is not paid by any company to promote the securities it covers; QuantSignals, its owner or staff may hold positions in securities KATY and FST cover. Past results, live or backtested, do not guarantee future results.

**Use cases / example prompts**

1. Read FST's view of a ticker: "What's FST's read on AMD?"
2. Check whether QuantSignals' signals agree on a name: "Does FST agree with the flow on NVDA?"
3. See how good the signals have been: "How good are QuantSignals' signals?"

**Prerequisites**: a QuantSignals account (free sign-up). FST's read and the calls need QS Premium or Gold.

**Data handling**: own API; no health data; no sponsored content (the free card links to our own Discord and plans).

**Reviewer note**: read-only finance information, "not personal investment advice" and the positions disclosure in every tool and on the card; US stocks, ETFs and their options only;
Open in FST passes the ticker only and never opens an order ticket; a Premium test account is available on request.

**Screenshots**: `store/fst/screenshots/1-amd-read.png`, `2-free-account.png`.

## Plugin bundle

Repository `henryzhangpku/katy-claude-plugin`, plugin path `plugins/fst`, branch `main`.

## Disclosure (directory policy, Henry 12-02)

Not personal investment advice: the same read goes to every user and does not consider anyone's own situation. QuantSignals is not paid by any company to promote the securities it covers; QuantSignals, its owner or staff may hold positions in securities KATY and FST cover.
