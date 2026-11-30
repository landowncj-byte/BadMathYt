# What if you found every gift card in your junk drawer?
What If · Hidden pile (money a store keeps) · compiled 2026-11-29 for 2026-12-02 · target ~53 s · script 170 words, grade 3.0

**Access note:** opened: Starbucks Corporation Form 10-K for fiscal year ended **Sept 28, 2025** (investor.starbucks.com PDF, text extracted locally): stored value card + loyalty deferred revenue roll-forward and the breakage paragraph. Search extracts: Bankrate gift card survey, Sept 2024 (YouGov, Aug 19–21 2024, n = 2,373): 43% hold an unused gift card/voucher/store credit, ~$27B total, $244 average. Bankrate page not opened directly. ✔ = primary · ✔1 = one source · FLAG.

**Why this one:** peg = gift-card season (December is the biggest gift-card month); everyone has one in a drawer; the twist (the store books the forgotten money as sales) is in the company's own filing. No advice — the CTA just asks how much is in their drawer.

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| People with an unused card | **43%** | | Bankrate 2024 survey https://www.bankrate.com/credit-cards/news/gift-cards-survey/ | ✔1 FLAG (survey; 2024 — check for a 2025/2026 edition) → "almost half of grown ups" |
| Total unused | **~$27B** | | same | ✔1 → "about twenty seven billion dollars" |
| Coffee chain balance | **$1,751.7M** at Sept 28, 2025 (cards + Stars loyalty) | | Starbucks 10-K FY2025, deferred revenue roll-forward https://s203.q4cdn.com/326826266/files/doc_financials/2025/q4/SBUX-9-28-2025-10-K-FINAL.pdf | ✔ primary → "almost two billion dollars on its cards" ⚠ includes loyalty Stars |
| Breakage (never redeemed) FY2025 | **$200.4M** company-operated + **$22.0M** licensed = **$222.4M** | 200.4 + 22.0 | same 10-K, "Stored Value Cards" note | ✔ primary → "about two hundred twenty million dollars" |
| Per day | **$609K** | 222.4M ÷ 365 | arithmetic | → "about six hundred thousand dollars a day" |
| No fees / no expiry (US) | "do not have an expiration date, nor do we charge service fees" | | same 10-K | ✔ primary (the card pays no interest either — common knowledge, FLAG) |

## Python check (pasted output)
```
py -c "liab=1751.7;brk=200.4+22.0;print('sbux',liab,'breakage',brk,'per day M',round(brk/365,3))"
sbux 1751.7 breakage 222.4 per day M 0.609
```

## Loop chain
STAKES: Maya's $50 card in the drawer, and the shop is happy if she forgets → QUESTION: why would a store want that? → HEAD FAKE: "the money is still hers, right? Yes." → snap: the store holds it meanwhile, $2B at one chain, paying nothing → TWIST: some never gets spent — $222M in a year, counted as sales → PAYOFF: $600K a day for coffee nobody drank → CALLBACK: the best sale is the coffee you forget to get → CTA.
Urgency: the card in the drawer slowly getting buried under junk; a "NEVER SPENT" counter ticking at $7 a second (609,000 ÷ 86,400 = $7.05/s).

## Safe vs not
Safe: "One big coffee chain" (narration; research names Starbucks, no logo on screen) · "counts it as sales" (10-K: breakage recognised as store revenue) · "In one year" (FY2025). Not safe: "the store steals your money" (breakage is legal and estimated; in some states unclaimed balances go to the state); "two billion of gift cards" (figure includes app Stars) → script says "on its cards", FLAG; "last year" (the FY2026 10-K may already be out — **recheck the newer figure before voicing**).

## Score
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 2 (December gift-card season) = **12/12**


## Fact check 2026-11-29
| Claim | Verdict | Source |
|---|---|---|
| Almost half have an unused card; about $27B | 43% and $27B confirmed (Bankrate/YouGov, Aug 2024, n = 2,373). 43% is not "almost half", so CHANGED to "about four in ten". No 2025 or 2026 edition found. | https://www.bankrate.com/credit-cards/news/gift-cards-survey/ (from search results; page not opened) |
| "almost two billion dollars on its cards" | CHANGED. Starbucks FY2025 10-K: $1,751.7M, but that combines stored value cards AND Stars loyalty. Script now "over one and a half billion dollars in cards and rewards". | https://s203.q4cdn.com/326826266/files/doc_financials/2025/q4/SBUX-9-28-2025-10-K-FINAL.pdf |
| About $220M never spent in one year | OK (breakage $200.4M company-operated + $22.0M licensed = $222.4M, FY2025; text read locally) | same 10-K, Stored Value Cards note |
| Counted as sales; no fees or expiry | OK (breakage recognised as store revenue; US cards have no expiry or service fees) | same |
| About $600K a day | OK (222.4M / 365 = $609K) | arithmetic |
| Newer FY2026 10-K | Not found (FY ended 27 Sept 2026; only the earnings release is out). "In one year" stays true. Recheck before voicing if possible. | https://investor.starbucks.com |
