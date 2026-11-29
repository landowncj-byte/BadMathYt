# What if you sold all the gold in Fort Knox?
What If · Pile + price twist (book value vs real price) · compiled 2026-11-29 for 2026-12-01 · target ~55 s · script 177 words, grade 2.8

**Access note:** Treasury "Status Report of U.S. Government Gold Reserve" (fiscal.treasury.gov) and FRED series FKKYGBV (book value, unchanged through Oct 2026) via search extracts; Mint bar size via usmint.gov search extract (page 403 to the fetcher). **Gold price is the soft input:** Kitco snapshots $4,011.70/oz (2026-10-26) and ~$3,880 (undated, ~mid-Nov 2026). Script says "about four thousand dollars an ounce". **Re-check the spot price the day you voice**; if it is under ~$3,500 or over ~$4,500, re-run the check and change "close to six hundred billion" / "one point six million".

**Why this one:** famous place (grandma test), a giant gold pile, and a twist almost nobody knows: the government's books still value the gold at the legal price set in 1973, $42.22/oz, about one cent for every real dollar. Peg: Fort Knox audit talk keeps resurfacing; gold hit a record in Jan 2026 ($5,589).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Gold at Fort Knox | **147,341,858.382 troy oz** | | Treasury gold report https://fiscal.treasury.gov/resources/gold-report/21-02 ; FRED https://fred.stlouisfed.org/series/FKKYGBV | ✔2 |
| Legal (book) price | **$42.2222/oz**, set 1973 | | Treasury report (31 USC 5116–5117); data.gov https://catalog.data.gov/dataset/u-s-treasury-owned-gold | ✔2 |
| Book value | **$6,221,097,412.78** | oz × 42.2222 | Treasury report; FRED (Oct 2026) | ✔2, our calc matches |
| Standard bar | **~400 troy oz, ~27.5 lb**, 7 × 3⅝ × 1¾ in | | US Mint https://www.usmint.gov/about/tours-and-locations/fort-knox ; Coin World | ✔2 (bars vary, so "about") |
| Bars | **≈ 368,355** | oz ÷ 400 | arithmetic | approx → "about three hundred sixty-eight thousand" |
| Two-year-old | ~27 lb (50th percentile, 24 months) | | CDC growth charts https://www.cdc.gov/growthcharts/ | ✔1 FLAG (from memory, ~12.2–12.7 kg) |
| Gold price | **~$4,000/oz** | | Kitco https://www.kitco.com/charts/gold ($4,011.70 on 2026-10-26) | ✔1 FLAG (moves daily) |
| Real value | **~$589B** @4,000 · $572B @3,880 · $591B @4,011.70 | oz × price | arithmetic | → "close to six hundred billion" |
| Ratio | **94.7×** | 4,000 ÷ 42.22 | arithmetic | → "almost one hundred times" |
| One bar, books | **$16,889** | 400 × 42.2222 | arithmetic | → "seventeen thousand" |
| = months of pay | 3.16 | 16,889 ÷ (64,064 ÷ 12), BLS Q3 2026 median | BLS https://www.bls.gov/news.release/archives/wkyeng_10212026.htm | → "about three months of pay" |
| One bar, real | **$1,600,000** | 400 × 4,000 | arithmetic | ✔ |
| = houses | 3.84 | ÷ $416,700 (NAR Oct 2026 median) | NAR https://www.nar.realtor/newsroom/existing-home-sales-decreased-5-5-percent-october-nar-report | → "almost four houses" |
| Cents per real dollar | 1.06 | book ÷ real | arithmetic | → "about one penny for every real dollar" |

## Python check (pasted output)
```
knox book 6221097413 bars 368355 mkt@4000 589.4 B ratio 94.7 bar book 16889 bar mkt 1600000 bar/house 3.84 bar book / month pay 3.16 @3880 571.7 @4011.70 591.1 cents per $ 1.06
```
One-liner: `py -c "o=147341858.382;print(round(o*42.2222),round(o/400),round(o*4000/1e9,1),round(400*42.2222))"` → `6221097413 368355 589.4 16889`

## Loop chain
STAKES: guard + "worth just six billion" → QUESTION: is six billion the real price? → HEAD FAKE: the big number sounds right → snap: 1973 price → RE-HOOK: one brick on the books vs real → PAYOFF: ~$600B → CALLBACK: one penny per real dollar → CTA: sell or keep one brick?
Urgency: a price board spinning up from $42 to $4,000 like a slot machine.

## Safe vs not
Safe: "the books use a price set by law in 1973"; "about 368,000 bricks" (approx). Not safe: any claim the gold is missing or never audited; "you can visit" (no public tours); an exact real value (price moves). No advice about buying gold.

## Score
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 1 (gold record year, audit talk, no fixed date) = **11/12**


## Re-check 2026-11-29 (before voicing)
Kitco spot $3,653 (11:20 ET, Nov 29), JM Bullion $3,667. At $3,650: total $537.8B, ratio 86.4x, bar $1,460,000 = 3.5 houses ($416,700), 1.16 cents per $. Script changed to "about three thousand six hundred", "almost ninety times", "about one point five million", "more than three houses", "more than five hundred billion". "About one penny for every real dollar" still holds. Sources: https://www.kitco.com/charts/gold , https://www.jmbullion.com/charts/gold-price/
