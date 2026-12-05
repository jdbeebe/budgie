# 1. Review: a self-serve start with upsells

*Step 1 of this project's working thread. The question: review the GOTTABUDGE research doc and work out how to run a "self-serve to start, then upsell" model where organizations manage, or cut and optimize, their budget.*

Source: [`research/gottabudge-full-overview.md`](research/gottabudge-full-overview.md) (exported from the Google Doc "CODENAME: GOTTABUDGE | Full Overview"). The whole report was reviewed except part of Section 3 (the second half of the Salesforce deep-dive and the EverTrue deep-dive), which are vendor profiles and don't change this analysis.

## The core problem with the doc's plan

The doc ends with this model: start with a contingency-fee consulting engagement, then move the client onto a SaaS subscription. That's consulting first, software second. Its own research shows why that sells slowly:

- **Many people have to agree.** Purchases go through committees, procurement offices, IT security reviews and VP sign-off.
- **The sales cycle is long.** The doc estimates 6–12 months to sign one institution.
- **Clients hand sensitive contract data to an unknown firm** before there's any proof it works.
- **The benchmark data, the real advantage, can't exist until there are already many clients.**

A self-serve start reverses the order. Give one person a tool they can start using today without asking anyone. Their own data becomes the reason they pay later.

## Design rule: the free tier slips past procurement

| What triggers procurement | How the self-serve tier avoids it |
|---|---|
| Donor or constituent data, which triggers an IT security review | **Never touch donor data.** Take in only contracts, invoices and spending exports. |
| Integrations with existing systems | None needed at first. Upload PDFs, upload a CSV from accounting, or forward invoices by email. |
| Spending above the quote threshold (about $5k–10k) | Free, or paid tiers priced under the company-card limit. |
| Multi-year commitments | Monthly or annual billing, cancel anytime. |
| An "outside consultant" doing procurement | Present it as a **budget tool** the buyer runs. You're not acting on their behalf until they ask. |

The first user is the **Director or AVP of Advancement Services** at a university, or the **CFO or development operations lead** at a nonprofit. The doc says this person usually controls the tech budget.

## The product, in two halves

- **Manage:** list every tool, track renewal dates and notice windows, spot auto-renewals and built-in price increases, produce a board-ready spending summary. This keeps people coming back all year, so it drives **retention**.
- **Cut and optimize:** compare prices to peers, find unused seats and duplicate tools, model budget cuts, run negotiations. This produces the **revenue spikes**.

## The tiers

| Tier | Price (assumption) | What's included | Who it's for |
|---|---|---|---|
| **Free: Renewal Radar** | $0 | AI reads contract terms (renewal date, notice period, price increase clauses, auto-renew). Renewal calendar and alerts. Spending by category. A limited **"Overpay Score"**: where you rank, not the full peer data. | Anyone, including nonprofits under $5M |
| **Pro: Budget Desk** | About $200–400/month, under company-card limits | Full peer benchmarks by group (size, type, region). Negotiation playbooks for each vendor. AI-drafted counteroffers and renewal emails. A **"Cut X%" planner** with risk to fundraising flagged. Seat-use review. CFO and board reports. Multiple users. | Orgs above $5M, the people who own the budget |
| **Negotiation Desk** | **20% of first-year savings** per contract, no savings means no fee; flat fee for small contracts | A human expert runs the renewal or RFP. Bought one contract at a time from inside the app. | Any user with a large renewal coming up |
| **Enterprise / Advisory** | Annual retainer, priced by spend under management | Many units in one account (central office, athletics, colleges, foundations). Procurement-compliance workflows (three-bid records, sole-source justification drafts). SSO. RFP support. | Public universities, multi-campus systems, hospital foundations |
| **Later: Cohort Deals** | Members pay an admin fee | Group negotiations organized across the platform's users. | Once there's scale |

**Never take vendor commissions at any tier.** The doc flags this as a conflict of interest, and public institutions generally can't accept it. "We're paid only by you" is part of the pitch.

## What triggers each upsell

1. **A renewal is 90–120 days out and the Overpay Score is high** → "Want us to negotiate this one? No savings, no fee." The main path from free to the done-for-you service.
2. **Leadership asks for budget cuts** → the "Cut X%" planner is in Pro.
3. **The board meets or the budget is being built** → board reports are in Pro. Universities usually run a July–June fiscal year, so fall is the season.
4. **A second unit joins** (a college, or athletics fundraising) → Enterprise. The doc notes athletics often buys tools separately.
5. **The user hits free-tier limits** → more than N contracts, more than one user, or wanting the full benchmark.

## Two problems from the doc that self-serve solves

- **Disputes over what counts as savings.** The contract the user uploaded *is* the starting price, timestamped before you get involved.
- **Benchmark data with no clients yet.** Give-to-get: you see peer prices only after adding your own. Organizations under $5M (excluded by the doc because consulting fees wouldn't pay) are worth having as free users because they supply data.

## Getting the first users

- **A free "Advancement Tech Savings Calculator"** that ends with "Upload one contract to see your real number."
- **An annual "Advancement Tech Spend Report"** from anonymized platform data: marketing, a CASE or AFP session, press coverage.
- **Community foundations or funders sponsor Pro for their grantees.**
- **NAEP and procurement offices as allies:** Enterprise compliance features help their staff rather than replace them.
- **Shareable savings summaries** clients can show their board and peers.

## Risks to deal with early

1. **Vendor contracts often treat pricing as confidential.** Get a legal review. Show a figure only when at least 5 organizations contribute, have users confirm their right to share, and never show one organization's contract.
2. **Cutting tools that make money.** The cut planner must weigh the effect on fundraising (doc Section 8).
3. **Vendor pushback** on price transparency. Keep benchmarks anonymous and lead with organizing renewals.
4. **Public universities.** The negotiation service stays an adviser working through procurement (doc Section 6).
5. **A factual error in the doc.** It says Blackbaud was taken private by a PE firm in 2022. Blackbaud is still publicly traded (Nasdaq: BLKB), with an activist investor stake rather than a buyout. The research is from Feb 2025, so check other vendor details too.

## A rough economic check (doc benchmarks plus assumptions)

- **$10M nonprofit:** about $300K tech spend × 15% savings = $45K; a 20% fee = **$9K**.
- **Mid-size university advancement office:** about $1M × 12% = $120K; a 20% fee = **$24K**, plus a possible Enterprise retainer.
- Pro alone (about $3–5K a year) won't build a big business. It buys retention and data. **Most of the money comes from how many Pro users buy the negotiation service and from Enterprise growth.**

## A 90-day plan for the first version

1. **Weeks 1–4:** contract upload, AI term extraction, renewal calendar, email alerts. No integrations.
2. **Weeks 5–8:** category breakdown, a first Overpay Score (from published pricing and 10–20 pilot contracts), a "Request negotiation" button run by hand.
3. **Weeks 9–12:** Pro paywall, cut planner, board report export. Run 3–5 negotiations by hand for case studies.

**Metrics:** activation = first contract uploaded. The first renewal alert or overpay flag is the moment users see the value. Then free-to-Pro conversion, the share who buy a negotiation, and savings per account.
