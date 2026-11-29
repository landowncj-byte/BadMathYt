# What if someone paid for your house in $1 bills?
What If · Physical pile (volume) · compiled 2026-11-29 for 2026-12-01 · target ~55 s · script 173 words, grade 2.5

**Access note:** NAR Oct 2026 release (search extract); BEP size/thickness as in field-vs-court research (archived BEP FAQ); fridge capacity from Whirlpool/KitchenAid/RTINGS guides (search extracts). Statue of Liberty height (NPS) and CDC adult male weight are from memory — FLAG. A shoebox has no official size — FLAG (assumes a men's shoebox ≈ 13 × 7.5 × 4.5 in = 439 in³ vs 287 in³ needed).

**Why this one:** a house is the biggest thing most people ever buy. The head fake (one stack almost as tall as the Statue of Liberty) snaps to the opposite (it fits in her fridge), then the re-hook shrinks it again (a shoebox). **Overlap watch:** million-in-a-backpack (2026-11-27) also does cash volume; here the subject is the house, the hero prop is the fridge, and the $1-vs-$100 flip is secondary. Fresh = 1.

## The game
- House = NAR median existing-home price, Oct 2026: **$416,700** ("four hundred seventeen thousand").
- Bills packed flat in tight bricks, no gaps; fridge = a typical full-size French-door fridge, ~22 cu ft total inside (guides: most average ~22; range 19–31).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Median home | **$416,700** | | NAR https://www.nar.realtor/newsroom/existing-home-sales-decreased-5-5-percent-october-nar-report | ✔ primary |
| Bill size | 6.14 × 2.61 × 0.0043 in = **0.06891 in³** | | BEP FAQ (archived) https://webharvest.gov/peth04/20041015012917/http://www.moneyfactory.com/section.cfm/19 | ✔2 |
| One-stack height | **149.3 ft** | 416,700 × 0.0043 in ÷ 12 | arithmetic | ✔ |
| Statue of Liberty | 151 ft 1 in (base of statue to torch) | 149.3 vs 151.1 | NPS https://www.nps.gov/stli/learn/historyculture/statue-statistics.htm | ✔1 FLAG → "almost as tall as" |
| Cash volume | **16.62 cu ft** | 416,700 × 0.06891 ÷ 1,728 | arithmetic | ✔ |
| Fridge | ~22 cu ft (typical French door) | 16.62 ÷ 22 = 0.76 | Whirlpool https://www.whirlpool.com/blog/kitchen/guide-to-refrigerator-sizes-dimensions.html ; RTINGS https://www.rtings.com/refrigerator/learn/size-guide | ✔2 → "about three quarters of it". FLAG: usable space is less than advertised; it still fits a 22–25 cu ft unit with shelves out — show a big French-door fridge |
| Weight | **919 lb** | 416,700 × 1 g | BEP https://www.bep.gov/currency/faqs | ✔ |
| Grown men | 199.8 lb average US man (NHANES 2015–18) → 4.6 men | 919 ÷ 199.8 | CDC FastStats https://www.cdc.gov/nchs/fastats/body-measurements.htm | ✔1 FLAG → "more than four grown men" |
| In $100s | **4,167 bills, 287 in³, 17.9 in tall** | | arithmetic | → "about four thousand bills", "a shoebox" (FLAG) |

## Python check (pasted output)
```
house stack ft 149.3 vol ft3 16.62 fill of 22 0.76 lb 919 men 4.6 $100 bills 4167.0 vol in3 287 stack in 17.9
```
One-liner: `py -c "h=416700;v=6.14*2.61*0.0043;print(round(h*0.0043/12,1),round(h*v/1728,2),round(h/453.59237),round(h/100*v))"` → `149.3 16.62 919 287`

## Loop chain
STAKES: Emma, $417K in $1s, one hour to hide it → QUESTION: how much room? → HEAD FAKE: Statue-of-Liberty stack, "needs a garage" → snap: fits in the fridge (¾ full) → RE-HOOK: heavy, 919 lb → PAYOFF 2: in $100s, a shoebox → CALLBACK: "a whole house, under her arm" → CTA.
Urgency: a microwave clock counting down 60:00; the doorbell rings.

## Safe vs not
Safe: "about what a normal home sells for" (median). Not safe: "average home" (median); "the fridge could hold the weight" (don't claim); any talk of hiding cash from banks or taxes (keep it playful, no advice).

## Score
Hook 2 · Acted 2 · True 2 · Fresh 1 · Twist 2 · Peg 1 = **10/12**
