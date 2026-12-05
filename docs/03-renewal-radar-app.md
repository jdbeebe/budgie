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

## How it leads to paid tiers

- **"Have experts negotiate this"** sends the contract details and the user's email to the owner (`leads/<user>` in the artifact database). It's the lead for the Negotiation Desk.
- **Join the Pro waitlist** button.
- **Peer pricing benchmarks** stay locked until 5 similar organizations share. Users can opt in to add their terms anonymously (`pool/<user>`).

Only the artifact owner and editors can read `leads` and `pool`.

## Limits of this version

- **Saving** needs sign-in and at least Contributor access on the shared artifact; otherwise the stack is kept only in the browser.
- **Vendor profiles:** 14 starter profiles, marked "check before relying on it". Only Salesforce (Jan 31) and Blackbaud (Dec) have fiscal years.
- **Savings estimates** only where the math is sound: unused seats, increases above 3%, the cheaper of two overlapping tools (which assumes the other can do the job, so totals may be high).
- **Scanned PDFs** yield no text; the user is asked to paste instead.
- Opened from this repo outside Claude, contract reading, email drafting and account saving are off (they use the Claude artifact runtime).

## Screenshots

- [Laptop](screenshots/app-laptop.png) · [Laptop, dark](screenshots/app-laptop-dark.png) · [Phone](screenshots/app-phone.png) · [Contract detail](screenshots/app-contract-detail.png)
