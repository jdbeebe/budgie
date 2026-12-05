# 2. The vendor buying-terms engine

*Step 2 of this project's working thread. The ask: have the tool understand the vendors' budget and buying terms, and use that for recommendations.*

Price benchmarks tell a user they're paying too much. Knowing how each vendor sells tells them **what to ask for, when to ask, and which concessions that vendor tends to give**. That makes recommendations specific enough to act on, and much harder for a competitor to copy.

## 1. Two sets of terms to match

**The vendor's selling terms (one profile per vendor)**

| Term | Examples |
|---|---|
| What the price is based on | Records, users, contacts or modules; a share of funds raised; transaction fees |
| Tier cutoffs | Price rises past a set number of records or contacts |
| Standard contract terms | Usual length, auto-renewal, notice period, annual increase, early-exit rules |
| Discounts available | Longer terms, paying up front, bundles, nonprofit or education programs, giving a reference, timing |
| Sales calendar | Vendor fiscal year and quarter ends, when reps are under most pressure (Salesforce's fiscal year ends Jan 31, for example) |
| Cooperative purchasing contracts | Whether the vendor is on E&I, OMNIA or NET+ contracts, which can skip an RFP |
| Hidden costs | Premium support, payment processing, data export, implementation, moving data out |
| What usually gives | Which terms this vendor moves on (price cap, extra seats, training credits) and which it won't (list price) |

**The organization's buying terms (one profile per customer)**

- Fiscal year and when budget requests are due
- Quote and RFP thresholds, company-card limit, who has to approve
- Public or private, and which state rules apply (may be barred from indemnity or arbitration clauses; may need the right to cancel if funding is cut)
- Which cooperative contracts it can use
- Current contracts, usage and goal (cut, hold or invest)

## 2. Where the data comes from

1. **Curated by your team:** public pricing pages, company filings (fiscal years), cooperative contract documents, and **public university contracts**, which are open records under sunshine laws.
2. **Pulled from user uploads:** AI reads each contract into the same structure. Prices appear only as anonymized averages, and only once at least 5 organizations contribute.
3. **Negotiation results:** what each vendor actually gave up in negotiations you run. The most valuable source, and nobody else has it.

Every term records its source, date and confidence, shown next to any recommendation built on it.

## 3. How recommendations come out of this

Combine the uploaded contract, the vendor profile, the organization profile and peer prices into **dated, ranked actions**, each with estimated dollar impact, confidence, evidence, effort, risk to fundraising and a deadline. Illustrative examples:

- **Notice deadline:** "Auto-renews Jul 1 with 60-day notice. Send notice that you're reviewing the contract by **Apr 15**."
- **Vendor quarter end:** "Ask before the vendor's quarter closes on Mar 31."
- **Tier cutoff:** "248K records, next tier at 250K. Clean out inactive and duplicate records before the count date."
- **Price increase:** "Your contract raises prices 7% a year. Ask for a cap tied to inflation."
- **Cooperative contract:** "This vendor is on an E&I contract, which skips the RFP."
- **Fee structure:** "At your donation volume, a flat subscription costs less than the per-transaction fee."
- **Trade-off:** "Offer a 3-year term for a price cap and free extra seats; keep a clause to cancel if funding is cut."
- **Your own budget:** "Your budget request is due in February, so lock in the renewal price first."

## 4. A countdown plan for each renewal

**T-180** review usage and benchmarks → **T-120** decide to renew, renegotiate, consolidate or replace → **T-90** request quotes or plan an RFP if thresholds require it → **notice deadline** → **vendor quarter end** → **your budget lock** → **signature**.

## 5. How this maps to the tiers

- **Free:** deadlines plus a teaser ("3 negotiation options found, about $18K of potential savings").
- **Pro:** the full options, a script for each vendor, drafted emails, the countdown plan.
- **Negotiation Desk:** experts work the plan; results feed back into vendor profiles.
- **Upsell trigger:** a valuable contract close to its deadline → "Have us negotiate it."

## 6. What to build first

1. One structure for vendor terms, starting with the **top ~25 vendors** from the research landscape (Blackbaud, Salesforce, EverTrue/ThankView, Gravyty, Classy, iWave and so on).
2. Pull the same fields from every uploaded contract automatically.
3. Rule-based recommendations first (deadlines, tier cutoffs, increases above the peer range, cooperative matches). AI writes explanations and drafts, but **numbers come from data and are never made up**.
4. Every negotiation updates the vendor profiles.

## Risks

- **Wrong advice is a liability.** Show source and date, call it guidance not legal advice, and have a human review anything sent to a public institution.
- **Data goes stale.** Re-check profiles regularly; expire unconfirmed terms.
- **Contract confidentiality.** Structure (notice periods, increases) is less sensitive than prices. Still apply the 5-organization minimum and get legal review.

## Where this lives in the app

`app/index.html` implements the first version: `VENDORS` (14 starter profiles), `levers()` (the recommendation rules), `plan()` (the countdown) and `quarterEnds()` (vendor sales calendar). `ALTS` lists 47 alternative vendors with rough cost ranges by organization size, used by the Alternatives section and the "alternatives typically cost less" lever.
