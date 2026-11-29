# What if your true love really bought all twelve days of Christmas?
What If · Pile-up (gifts repeat every day) · compiled 2026-11-29 for 2026-12-01 · target ~55 s · script 182 words, grade 2.6

**Access note:** PNC's own 2025 press release was opened (pnc.mediaroom.com) and gives every gift price. The 2026 index was **not out yet** on 2026-11-29 (PNC usually releases late Nov / early Dec). If the 2026 index lands before voicing, swap the numbers and re-run the check. ✔2 = primary or two independent sources.

**Why this one:** news peg (the index drops every year right now, and the song is everywhere in December), a pile that grows on screen every "day", and two twists: (1) the gifts repeat, so the real bill is 4× the famous number; (2) the cheapest gift is eight people (minimum wage), the priciest is ten people.

## The game (stated assumptions)
- Prices = PNC Christmas Price Index 2025, "traditional" (in-store) prices.
- "Real bill" = PNC's "True Cost of Christmas": every repeat in the song (day n gets all gifts 1..n again) = 364 items.
- "One set" = each of the 12 gifts once ($51,476.12).
- "On day two, she gets a new partridge" = the song's "and a partridge in a pear tree" repeats every day (12 partridges total).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| One set of the 12 gifts | **$51,476.12** | sum of 12 prices | PNC release 2025-11-24 https://pnc.mediaroom.com/2025-11-24-PNCs-2025-Christmas-Price-Index-R-Holiday-Cheer-Comes-at-a-Premium ; Barchart/Finviz copies | ✔2 |
| True cost, all repeats | **$218,542.98** | Σ price_k × (13−k) | same PNC release (states $218,542.98) | ✔2 (matches our sum) |
| Items in the song | **364** | Σ k × (13−k) | arithmetic; PNC also says 364 | ✔ |
| Eight maids a-milking | **$58.00** = 8 × $7.25 (federal minimum wage, one hour) | 58 ÷ 8 = 7.25 | PNC release; federal minimum wage https://www.dol.gov/agencies/whd/minimum-wage | ✔2 |
| Ten lords a-leaping | **$16,836.14** per set; given 3 times (days 10–12) = $50,508.42 | ×3 | PNC release | ✔ |
| All birds in one set (partridge+tree, doves, hens, calling birds, geese, swans) | $16,171.64 < lords $16,836.14 | sum | arithmetic | ✔ ("lords cost more than all the birds put together", per set; includes the pear tree — FLAG, tiny margin $665) |
| Seven swans | $13,125.00 | | PNC release | ✔ |
| "Almost a whole year of pay" | $51,476 ÷ $64,064 = 0.80 | BLS Q3 2026 median weekly $1,232 × 52 | BLS https://www.bls.gov/news.release/archives/wkyeng_10212026.htm | ✔ |
| "More than half a house" | $218,543 ÷ $416,700 = 0.52 | NAR Oct 2026 median existing-home price | NAR https://www.nar.realtor/newsroom/existing-home-sales-decreased-5-5-percent-october-nar-report | ✔ |

## Python check (pasted output)
```
12days 51476.12 218542.98 364 lords x3 50508.42 birds 16171.64 maids/8 7.25 set/yr pay 0.804 true/house 0.524
```
One-liner: `py -c "p=[420.18,750,346.5,599.96,1649.9,930,13125,58,8856.88,16836.14,3797.48,4106.08];print(round(sum(p),2),round(sum(x*(12-i) for i,x in enumerate(p)),2))"` → `51476.12 218542.98`

## Loop chain (RULES 119)
STAKES: Jake, deadline Christmas, $51K → QUESTION: what's the real bill? → HEAD FAKE: "one set" → snap: gifts repeat → $218K → RE-HOOK: guess the cheapest gift → PAYOFF: eight maids $58 (minimum wage) vs lords $16.8K ×3 → CALLBACK: lords beat all the birds → CTA: lords or swans?
Urgency on screen: an advent calendar / "DAYS LEFT" counter and a receipt that keeps printing.

## Safe to say vs not
Safe: "a big bank adds it up every year" (PNC); "$51,000 for one set", "$218,000 for every gift in the song", "the maids get the lowest pay the law allows, for one hour".
Not safe: PNC's 2026 numbers until released; "the song costs $218K" without "every repeat"; "the maids are paid $7.25" as a universal fact (many states pay more — say "the lowest pay the law allows").

## Score (PIPELINE §1)
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 2 (December, annual PNC release) = **12/12**
