# What if you ran your whole house on AA batteries?
What If · Physical pile (count + weight) · compiled 2026-11-29 for 2026-12-02 · target ~57 s · script 184 words, grade 2.9

**Access note:** opened: EIA FAQ "How much electricity does an American home use?" (10,791 kWh, 2022 data, page updated 2024-01-08); EIA Electric Power Monthly Table 5.6.A (US residential price, Sept 2026 = 18.17 ¢/kWh); FHWA truck size & weight overview (80,000 lb). Search extracts: Energizer E91 datasheet (23.0 g typical weight; capacity only as a chart), older Eveready X91 sheet (2,900 mAh at 25 mA); Amazon Basics AA 48-pack price history (Slickdeals/Dealnews 2026: $10.39–$15, i.e. 21.6–31 ¢ each). ✔ = primary · ✔1 = one source · FLAG = assumption.

**Why this one:** everyone has a junk drawer of AAs; the pile is absurd and visual; the twist moves from money to weight. Different from every pile episode so far (cash/coins): here it's **energy**.

## The game
- "A normal home" = EIA average US residential customer, **10,791 kWh a year**.
- One AA alkaline at its very best (low drain) ≈ 2,900 mAh × ~1.0–1.2 V average ≈ 3 Wh. **Assumption: 3 Wh per AA (generous; at house-size drain an AA gives much less).** FLAG
- Battery price: **25 ¢ each** (big 48-pack, 2026 deal prices 21.6–31 ¢). FLAG volatile — "about a quarter for each one".
- Wall price: 18.17 ¢/kWh (EIA, Sept 2026).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Home use | **10,791 kWh/yr** | | EIA https://www.eia.gov/tools/faqs/faq.php?id=97&t=3 | ✔ primary (2022 data — recheck for a newer year) |
| Power bill | **$1,961/yr** | 10,791 × 0.1817 | EIA https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a | ✔ → "about two thousand dollars" |
| AA energy | **3 Wh** | 2,900 mAh × ~1.05 V | Eveready X91 sheet (search extract) | FLAG assumption |
| AAs per year | **3,597,000** | 10,791,000 Wh ÷ 3 | arithmetic | → "about three and a half million" |
| Per hour / day | **411 / 9,855** | ÷ 8,760 h / ÷ 365 | arithmetic | → "about four hundred every hour", "almost ten thousand every day" |
| Cost | **$899,250** | 3,597,000 × $0.25 | arithmetic | → "almost nine hundred thousand dollars" (at 31 ¢: $1.12M) |
| AA weight | **23.0 g** | | Energizer E91 datasheet (search extract) | ✔1 |
| Pile weight | **82,731 kg = 182,391 lb** | 3,597,000 × 23 g | arithmetic | → "one hundred eighty thousand pounds" |
| Big rig max | **80,000 lb** gross | 182,391 ÷ 80,000 = 2.28 | FHWA https://ops.fhwa.dot.gov/freight/sw/overview/index.htm | ✔ → "heavier than two fully loaded big rig trucks" |
| Cheaper | **459×** | 899,250 ÷ 1,961 | arithmetic | → "over four hundred times cheaper" |

## Python check (pasted output)
```
py -c "kwh=10791;wh=3.0;n=kwh*1000/wh;print('AA count',round(n),'cost@0.25',round(n*0.25),'cost@0.31',round(n*15/48),'kg',round(n*23/1000),'lb',round(n*23/453.59237),'semis',round(n*23/453.59237/80000,2),'bill',round(kwh*0.1817),'ratio',round(n*0.25/(kwh*0.1817)),'perhour',round(n/8760),'perday',round(n/365))"
AA count 3597000 cost@0.25 899250 cost@0.31 1124062 kg 82731 lb 182391 semis 2.28 bill 1961 ratio 459 perhour 411 perday 9855
```

## Loop chain
STAKES: Sam's $2,000 power bill, he wants to beat it → QUESTION: how bad can tiny cheap batteries be? → HEAD FAKE: "a quarter each" → snap: 400 an hour, 10,000 a day → RE-HOOK: the whole year → PAYOFF: 3.5M batteries, ~$900K → TWIST: the money isn't the worst part — 180,000 lb, two big rigs → CALLBACK: the wall plug does it for $2,000, 400× cheaper → CTA.
Urgency: a battery-level bar on the fridge draining; an hour clock ticking up the battery counter.

## Safe vs not
Safe: "even at its best" (we use the generous number, so the real pile is bigger) · "about a quarter for each one" (big-pack price). Not safe: naming a battery brand on screen; "exactly" any count; implying batteries are a real home-power option. No financial advice.

## Score
Hook 2 · Acted 2 · True 1 (energy per AA is an assumption; price volatile) · Fresh 2 · Twist 2 · Peg 1 (holiday toys eat batteries — "send to the parent buying batteries") = **10/12**


## Fact check 2026-11-29
| Claim | Verdict | Source |
|---|---|---|
| Power bill about $2,000 | OK. EIA 2022: 10,791 kWh per customer; Sept 2026 price 18.17 c/kWh gives $1,961. EIA 2024 is about 865 kWh/month (10,380/yr): still "about two thousand". | https://www.eia.gov/tools/faqs/faq.php?id=97&t=3 ; https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a |
| "Even at its best, one AA holds a tiny bit" | CHANGED to "Even a fresh one holds just a tiny bit". Energizer E91: 1.5 V, 23.0 g, about 2,900 mAh at 25 mA (roughly 3.6-4.3 Wh at best). The 3 Wh used is below best case and above heavy-drain reality, so it is a middle assumption. At 4 Wh it would be about 2.7M AAs and $675K; at house-size drain it is far more. "About three and a half million" and "almost nine hundred thousand" kept as a middle estimate. | https://data.energizer.com (E91 datasheet; weight read directly, capacity charts not machine-readable) |
| About a quarter each | Not verified live; earlier research cites 21.6-31 c for big 48-packs in 2026 (deal sites, not re-opened). "About" kept. | n/a |
| 400 an hour, about 10,000 a day, 3.5M a year, $899K, 459x cheaper | OK as arithmetic from 3 Wh | arithmetic |
| 180,000 lb; heavier than two big rigs | OK (3.597M x 23 g = 182,391 lb; 80,000 lb legal limit each) | https://ops.fhwa.dot.gov/freight/sw/overview/index.htm |
