# Claude directory submission: KATY

Two submissions in the developer portal (claude.ai/directory/manage → Submit new), in this order, then pair them:

1. **MCP connector**: QS Research (the remote server, with the KATY chart card).
2. **Plugin bundle**: this repository, plugin folder `plugins/katy`, branch `main`.

Before either: the end-to-end sign-in test (section 5), and this repository made **public** (publishing needs it;
validating and submitting work while it is private).

---

## 1. Connector

| Field | Value |
|---|---|
| Server URL | `https://research.quantsignals.xyz/mcp` |
| Server name (≤100) | QS Research: KATY forecasts |
| One-liner (≤200) | KATY's AI price forecast for US stocks, ETFs and indices: the range it expects, the chart and its live call record, plus options IV and news. Read-only. Not personal investment advice. |
| Categories (1–5) | Finance · Data & Analytics · Research |
| Documentation URL | https://research.quantsignals.xyz/claude |
| Privacy policy URL | https://quantsignals.xyz/privacy-policy |
| Support contact | the QS Discord (https://discord.gg/quantsignals) and the team's support email |
| Company / website | QuantSignals · https://quantsignals.xyz |
| Icon | `.claude-plugin/icon.png` (1024 × 1024, the KATY app icon) |
| URL slug (permanent) | `katy` (fallback `qs-research-katy`) |
| Authentication requirement | Required |
| Authentication method | OAuth 2.1, dynamic client registration (no client ID or secret to enter) |
| Allowed link URIs (card buttons use `ui/open-link`) | `https://research.quantsignals.xyz` (read-only chart resources) |
| Use cases | Read only |

**Description (≤2,000)**

> KATY is QuantSignals' AI price-forecast model. Connect your QuantSignals account and ask Claude for KATY's read on
> any US stock, ETF or index. Claude shows KATY's chart right in the conversation: the range it expects
> by the path's end, the recent candles, KATY's forward model path from the latest bar, a ±1σ / ±2σ band sized from
> KATY's own backtest error and calibrated on live outcomes, the backtest line (marked as a backtest), and, when there
> is one, KATY's live call record: every call counted once, scored after trading costs against SPY, with its as-of date.
>
> Five read-only tools:
> • KATY price forecast: the ±1σ range at the path's end, where the path ends and when, its direction in one word
>   (up, down or flat), the ±2σ band and the live call record, hourly or daily, with the chart card.
> • Options IV: are a stock's options cheap or rich right now? Implied against realized volatility on the live chain.
> • Market news for a ticker: the QS News Reader's recent headlines, ranked by impact and labelled good, bad or
>   unclear for holders.
> • My trades and My P&L: your own closed trades on the accounts you connected to QuantSignals (stocks, options,
>   Kalshi), each marked FST (QS automation opened it) or manual, and the P&L of each side.
>
> Sign in with Discord, Google, Apple or email. Historical chart data, backtest and track record remain available;
> the current forecast is shown if included in existing account access. Otherwise it is marked unavailable without
> a purchase prompt. Nothing here places, changes or cancels an order or changes your account. KATY's line is a model path, not a price target.
>
> Not personal investment advice: the same read goes to every user and does not consider anyone's own situation. QuantSignals is not paid by any company to promote the securities it covers; QuantSignals, its owner or staff may hold positions in securities KATY and FST cover. Past results, live or backtested, do not guarantee future results.

**Data handling**

- API: our own (first-party), served from research.quantsignals.xyz.
- Personal data: the QuantSignals account id and email from sign-in, the plan tier, a hashed connection token, the
  client that connected and when it was last used. The "My" tools read the signed-in member's own trade records from
  their QuantSignals-connected accounts at request time, read-only (cached five minutes in memory, not
  stored). Each read is authorised by a short-lived (two-minute), single-use assertion made from that member's
  own sign-in, so the trade records of one member can never be read for another. No conversation content is
  stored.
- Third-party sending: none from the connector. (Market data comes into our servers from licensed vendors; nothing
  about the user goes out.)
- Retention: access tokens one hour; a connection lasts up to 30 days, then the person signs in again; revoked on
  request.
- Personal health data: no. Sponsored content: no. Under-18 use: not intended (financial content).

**Example prompts** (also the screenshot captions)

1. What does Katy say about NVDA this week?
2. Show me Katy's daily forecast for SPX.
3. Are AMD options cheap or expensive right now?
4. Any news that matters for TSLA today?

**Screenshots (MCP Apps: 3–5 PNG, ≥1000 px wide, cropped to the card, no prompt in the image)**

`store/screenshots/`: `1-nvda-hourly.png`, `2-spx-daily.png`, `3-free-account.png`, each paired with its prompt above.

**Compliance**: the seven acknowledgements are yours to read and tick. What is true for this connector: first-party
API; no money or asset transfers; no AI image/video/audio generation; tool descriptions carry no hidden instructions;
no conversation data collected; public docs at /claude.

---

## 2. Plugin bundle

| Field | Value |
|---|---|
| Repository | `henryzhangpku/katy-claude-plugin` (public before publishing) |
| Plugin path | `plugins/katy` |
| Branch | `main` |
| Name / version | `katy` (raise `version` in `plugins/katy/.claude-plugin/plugin.json` with every release) |
| Pair with | the QS Research connector above |

Data handling step: same answers as the connector. The plugin itself runs nothing locally: one slash command, one
skill, and the remote MCP server.

Publish setting: leave "reviewer publishes each version" for the first listing; auto-publish can come later.

---

## 3. Reviewer test account

Policy 3D asks for "a standard testing account with sample data". Make a QuantSignals login with full forecast access for the
reviewer (a test email you control, not a real member). **Do not put it in the portal.** Send it only when a reviewer
emails asking for test access (Verified review).

## 4. After it is live

- Server changes (tools, card, sign-in) are live for everyone on deploy; no resubmission.
- Plugin changes: bump `version` in the plugin's `plugin.json` and push. The portal picks the commit up within about
  6 hours as a new version; request publishing on it.

## 5. End-to-end test (before submitting)

1. claude.ai → Settings → Connectors → Add custom connector → `https://research.quantsignals.xyz/mcp` → Connect.
2. Sign in on the QuantSignals page, press Allow.
3. Ask the four example prompts. Check the chart card draws, no subscription or checkout buttons appear, and a crypto or futures ask gets a
   plain "not available here".
4. Repeat once with a free account: the unavailable card shows historical data and no purchasing links. Refresh the free-account screenshot for submission after deploying the server fix.
5. Claude Code: install the plugin, `/mcp` → `plugin:katy:qs-research` → Authenticate, then `/katy NVDA`.

## Disclosure (directory policy, Henry 12-02)

Not personal investment advice: the same read goes to every user and does not consider anyone's own situation. QuantSignals is not paid by any company to promote the securities it covers; QuantSignals, its owner or staff may hold positions in securities KATY and FST cover.
