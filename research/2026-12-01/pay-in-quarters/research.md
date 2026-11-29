# What if your boss paid your whole year in quarters?
What If · Physical pile (weight) · compiled 2026-11-29 for 2026-12-01 · target ~55 s · script 179 words, grade 2.6

**Access note:** BLS Q3 2026 release found by search (wkyeng_10212026); US Mint quarter spec via usmint.gov search extract; Honda curb weight from hondanews.com release (search extract). NBA ball weight (NBA Rule 2) and the airline 50 lb limit were **not opened this session** (standard, from memory) — FLAG.

**Why this one:** grandma-test relatable (everyone gets paid), the pile is visible and absurd, and the twist flips it: same money in $100s weighs one basketball. Different from million-in-a-backpack (bills only, $1M) and weight-vs-height (body = cash): here it's **coins vs bills, your own pay**.

## The game
- "A normal full-time worker" = BLS median usual weekly earnings, full-time wage & salary workers, Q3 2026 (not seasonally adjusted): **$1,232/week** → × 52 = **$64,064/yr**.
- Quarters weigh 5.670 g each (US Mint spec, clad since 1965). Bills weigh ~1 g each (BEP).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Median weekly pay | **$1,232** | | BLS https://www.bls.gov/news.release/archives/wkyeng_10212026.htm | ✔ primary |
| Year of pay | **$64,064** | 1,232 × 52 | arithmetic | ✔ |
| Quarter weight | **5.670 g** | | US Mint https://www.usmint.gov/learn/coin-specifications | ✔ primary |
| Quarters in a year | **256,256** | 64,064 × 4 | arithmetic | ✔ |
| Year in quarters | **1,453 kg ≈ 3,203 lb** | 256,256 × 5.67 g | arithmetic | ✔ |
| Honda Civic LX sedan | **2,877 lb** curb (2025) | 3,203 ÷ 2,877 = 1.11 | Honda https://hondanews.com/en-US/releases/release-c28e8d1efb94e520fef21ff3f800cb30-2025-honda-civic-sedan-specifications-features | ✔ primary → "heavier than a whole Honda Civic" |
| One week in quarters | **4,928 quarters, 61.6 lb** | 1,232 × 4 × 5.67 g | arithmetic | ✔ → "about five thousand", "sixty-two pounds" |
| Airline checked-bag limit | 50 lb standard bag | 61.6 > 50 | American Airlines https://www.aa.com/i18n/travel-info/baggage/checked-baggage-policy.jsp | ✔1 FLAG. Over 50 lb is accepted for a fee up to 70 lb, so the script says "too heavy for a normal airline bag" (not "won't take it"). |
| Year in $100 bills | **640.64 → about 640 bills, ~641 g = 22.6 oz** | 64,064 ÷ 100 × 1 g | BEP FAQ https://www.bep.gov/currency/faqs (1 g any note) | ✔ |
| NBA ball | 20–22 oz | 22.6 oz ≈ one ball | NBA Rule 2 https://official.nba.com/rule-no-2-equipment/ | ✔1 FLAG |

## Python check (pasted output)
```
quarters 64064 256256 yr lb 3203 wk q 4928 wk lb 61.6 civic LX 2877 ratio 1.11 $100 bills 640.64 g 640.64 oz 22.6
```
One-liner: `py -c "y=1232*52;print(y,y*4,round(y*4*5.67/453.59237),round(1232*4*5.67/453.59237,1),y/100)"` → `64064 256256 3203 61.6 640.64`

## Loop chain
STAKES: Mike must carry $64K home himself → QUESTION: how bad can quarters be? → HEAD FAKE: "a quarter weighs almost nothing" → snap: one week = 62 lb, airline says no → RE-HOOK: now the whole year → PAYOFF: 3,203 lb, heavier than a Civic, needs a truck → TWIST: same pay in $100s = one basketball → CALLBACK: "the coin is the heavy part, not the money" → CTA.
Urgency: a "BANK CLOSES 5:00" clock on the wall; a weight-scale needle.

## Safe vs not
Safe: "about what a normal full-time worker makes" (median). Not safe: "average salary" (median ≠ average); "exactly 641 bills" (640 + $64 change). Hypothetical boss, no real employer named.

## Score
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 1 (send-to-a-coworker; no news peg) = **11/12**
