<p align="center"><img src="brand/lockup-dark-text.png" alt="GottaBudge" width="420"></p>

![Renewal Radar](docs/screenshots/app-laptop.png)

# Budgie (GottaBudge)

GottaBudge helps universities, hospital foundations and nonprofits manage, cut and optimize what they spend on advancement and fundraising software.

The plan is a **self-serve free tool that leads to paid tiers**:

1. **Free: Renewal Radar.** Upload contracts. Get every renewal and notice deadline on a timeline, specific levers for each contract, 10 reports Claude can rewrite or expand, and the alternatives to each vendor with rough yearly costs.
2. **Pro: Budget Desk.** Peer price benchmarks, negotiation playbooks for each vendor, a "Cut 15%" planner and board reports.
3. **Negotiation Desk.** Experts run the renewal for you, for 20% of first-year savings. No savings, no fee.
4. **Enterprise.** Multi-unit accounts (central office, athletics, colleges, foundations) with procurement-compliance workflows.

See [docs/strategy.md](docs/strategy.md) for the full model.

## What's here

| Path | What it is |
|---|---|
| `app/index.html` | The free Renewal Radar app: one self-contained HTML page |
| `app/assets/` | Logo and favicon the app loads |
| `brand/` | Logo files: the parakeet alone (`mark-512.png`, `mark-full-res.png`), the parakeet with the name (`lockup-dark-text.png` for light backgrounds, `lockup-light-text.png` for dark ones), and the original illustration |
| `docs/` | The working thread step by step ([docs/README.md](docs/README.md)): review and business model, vendor-terms engine, the app, the brand. `docs/strategy.md` is the one-page summary |
| `docs/research/gottabudge-full-overview.md` | The original research report (market, vendors, procurement, compliance, go-to-market) |
| `docs/screenshots/` | The app on laptop, phone and in dark mode |
| `tools/` | Scripts that rebuild the logo files from the original illustration |

## Running the app

The app is live as a Claude artifact: <https://claude.ai/artifact/FkQrmxevztZdBJSWErXKxP>

To view it locally, open `app/index.html` in a browser, or serve the folder:

```sh
cd app && python3 -m http.server 8000
```

The local version runs with example data and saves to the browser only. Three features come from the Claude artifact runtime (`window.claude.use(...)`) and only work in the hosted version:

- **`sample`:** Claude reads uploaded contracts and drafts renewal emails.
- **`db`:** each user's stack is saved to their account, plus the anonymous benchmark pool (`pool/<user>`) and upsell requests (`leads/<user>`).
- **`user`:** identifies the signed-in user.

Outside Claude these return nothing, and the app falls back to manual entry and saving in the browser.

## How the recommendations work

All levers are rules in `app/index.html` (`levers()` and `plan()`). They combine four inputs:

- **The contract:** renewal date, auto-renew, notice period, yearly increase, seats, pricing tier.
- **A starter vendor profile:** how the vendor prices, its fiscal year, and what it usually negotiates on (`VENDORS`).
- **The organization:** type, fiscal-year start, quote threshold.
- **The rest of the stack:** tools that overlap in one category.
- **The alternatives catalog:** other vendors in the same category with rough yearly cost ranges by organization size (`ALTS`). These ranges are estimates, not quotes.

Savings estimates are only calculated where the math is sound: unused seats, increases above 3%, and the cheaper of two overlapping tools. Vendor profiles are starter data. Check them before relying on them.

## Regenerating the logo

See [docs/04-brand.md](docs/04-brand.md).
