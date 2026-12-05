# 3. The free self-serve app: Renewal Radar

*Step 3 of this project's working thread. The ask: build the lightest version of the free, self-serve experience.*

Live version: <https://claude.ai/artifact/FkQrmxevztZdBJSWErXKxP> · Source: [`../app/index.html`](../app/index.html)

![Renewal Radar on a laptop](screenshots/app-laptop.png)

## What a new user gets

1. **An example stack on first visit:** a fictional university with 8 contracts. The first real contract replaces the examples, or the user can start empty.
2. **Adding a contract:** upload a PDF or text file, or paste the text. Claude reads the terms (cost, renewal date, auto-renew, notice period, yearly increase, seats, pricing tier) and quotes the line each came from. The user checks and saves. Entering terms by hand also works.
3. **The radar:** a 12-month timeline with one row per contract, showing the review window, the notice deadline and the renewal date. Rows needing action within 30 days are red.
4. **Headline numbers:** days to the next deadline, yearly spend tracked, renewals in the next 180 days, estimated savings found, notice windows missed.
5. **A detail view for each contract:** a dated countdown, levers (see [02-vendor-terms-engine.md](02-vendor-terms-engine.md)), the vendor's starter profile, and a Claude-drafted email to the account rep that uses only the contract's real numbers.
6. **Organization settings:** type, size, fiscal-year start and quote threshold, which shape the timing and the levers.

![Contract detail](screenshots/app-contract-detail.png)

## Examples and reports

- **See an example** (header button) shows an example contract list at any time without touching your own. **Show another example** loads a different made-up organization (a public university foundation, a children's hospital foundation, a food bank, a prep school, an arts nonprofit), with contracts generated fresh each time. **Back to my stack** returns you. Adding a contract while viewing an example switches back to your own list first.
- **Reports:** 10 reports built from whichever contract list is on screen:

| # | Report | What it shows |
|---|---|---|
| 1 | Renewal calendar | What renews each month for the next year, and the heaviest month |
| 2 | Notice deadlines | Last day to act before each auto-renewal; missed windows; missing notice periods |
| 3 | Savings found | Every lever with a dollar estimate, ranked |
| 4 | Spend by category | Share of spend per category and overlapping tools |
| 5 | Price increase exposure | What yearly increases add over 3 years, and what a 3% cap would save |
| 6 | Seats and tiers | Unused seats and records near a pricing tier |
| 7 | Vendor concentration | Share of spend per vendor and the top-three share |
| 8 | Next-year budget | Projected cost for the next fiscal year if everything renews as written |
| 9 | Negotiation priorities | Contracts ranked by savings and urgency, with the first move for each |
| 10 | Board summary | One page of key figures and top actions for a CFO or finance committee |

  Each report's figures are calculated in the page. **Regenerate** asks Claude for a fresh write-up from a different angle; **Go deeper** adds second-order effects, questions for each vendor and what data is missing. Claude is told to use only the report's numbers. **Previous/Next report** pages through all 10, and **Copy report** copies the figures plus Claude's text. Outside Claude, the figures still work; the write-ups don't.

![Reports](screenshots/app-reports.png)

## Alternatives and rough costs

The **Alternatives** section, below Reports, lists other vendors for any contract or category:

- **Pick a contract** (or browse a category) and an operating budget size. It defaults to the organization's size.
- **Each row** shows who the vendor suits, how it prices, whether it **publishes pricing** or is **quote-based**, a rough yearly cost range for that size, the difference from what you pay (by the range's midpoint; within 10% reads "About the same"), and how hard switching is (Low, Medium or High).
- **The bars share one scale**, with a red line at what you pay, so cheaper and pricier options are visible at a glance. Your current contract sits on top with the typical range for its own vendor.
- Vendors usually sold to other sizes or types (for example, college-only tools at a nonprofit) are hidden unless you tick **Include vendors usually sold to other sizes or types**. Tools you already use in that category are marked **You also use this**.
- **Ask Claude for a shortlist** picks 2 or 3 alternatives worth a quote, says whether staying and negotiating is likely better, and lists questions to ask. Claude only gets the catalog ranges, so it can't invent prices. **Regenerate** gives a fresh angle.
- Each contract's detail has a **See alternatives** button. When at least two alternatives' midpoints are 25% or more below what you pay, the contract also gets an **"N alternatives typically cost less"** lever.

The catalog (`ALTS` in `app/index.html`) has 47 vendors across all 7 categories. **The ranges are rough planning estimates, not checked quotes**, and the page says so. Real prices depend on records, users, modules and transaction volume. Before relying on them, check vendors that publish pricing against their websites, and replace the rest with real quotes or, later, anonymized peer data.

![Alternatives](screenshots/app-alternatives.png)

## How it leads to paid tiers

- **"Have experts negotiate this"** sends the contract details and the user's email to the owner (`leads/<user>` in the artifact database). It's the lead for the Negotiation Desk.
- **Join the Pro waitlist** button.
- **Peer pricing benchmarks** stay locked until 5 similar organizations share. Users can opt in to add their terms anonymously (`pool/<user>`).

Only the artifact owner and editors can read `leads` and `pool`.

## Limits of this version

- **Saving** needs sign-in and at least Contributor access on the shared artifact; otherwise the stack is kept only in the browser.
- **Vendor profiles:** 14 starter profiles, marked "check before relying on it". Only Salesforce (Jan 31) and Blackbaud (Dec) have fiscal years.
- **Savings estimates** only where the math is sound: unused seats, increases above 3%, the cheaper of two overlapping tools (which assumes the other can do the job, so totals may be high).
- **Alternative cost ranges** are estimates in the page, not sourced data. Fee-based tools (online giving, events) vary most with volume.
- **Scanned PDFs** yield no text; the user is asked to paste instead.
- Opened from this repo outside Claude, contract reading, email drafting and account saving are off (they use the Claude artifact runtime).

## Screenshots

- [Laptop](screenshots/app-laptop.png) · [Reports](screenshots/app-reports.png) · [Board summary report](screenshots/app-report-board.png) · [Another example](screenshots/app-another-example.png) · [Laptop, dark](screenshots/app-laptop-dark.png) · [Phone](screenshots/app-phone.png) · [Contract detail](screenshots/app-contract-detail.png) · [Alternatives](screenshots/app-alternatives.png) · [Alternatives, phone](screenshots/app-alternatives-phone.png)
