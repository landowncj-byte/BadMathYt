# What if you could keep every coin in the Trevi Fountain?
What If · Pile + who-gets-it twist · compiled 2026-11-29 for 2026-12-01 · target ~58 s · script 189 words, grade 2.9

**Access note:** all via search extracts (Euronews, Al Jazeera, Wanted in Rome, catholic.org, Il Sole 24 Ore, Turismo Roma); no page opened directly. 2025 total €1.86M = Caritas Roma's figure as reported. The gate revenue (€6M/yr) is a city **estimate** (Il Sole 24 Ore), so the line says "the city thinks". "A euro is worth a little more than a dollar": EUR/USD has been above 1.0 through 2025–26 as far as known — FLAG, check the rate the day you voice. "Can get you fined": Rome's urban rules ban taking coins from / wading in fountains (fines reported) — ✔1 FLAG. €1 coin weight 7.50 g from memory (ECB) — FLAG.

**Why this one:** a world-famous place, a ritual everyone pictures, a real coin pile swept out by workers, and two twists: the money feeds the poor (not the city), and Rome's new €2 gate (from 2026-02-02) is expected to make ~3× what the wishes do.

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Coins collected 2025 | **€1.86 million** | | Caritas Roma via press: https://www.catholic.org/news/international/europe/story.php?id=79893 ; Caritas 2022–25 report as reported | ✔2 (press quoting Caritas) |
| Earlier years | 2022 €1.4M; 2023 ~€1.6M | | Euronews 2024 https://euronews.com/travel/2024/03/29/tourists-throw-over-1-million-into-italys-trevi-fountain-each-year-heres-what-happens-to-i | ✔ (not voiced) |
| Per day | **€5,096** | 1.86M ÷ 365 | arithmetic | → "about five thousand euros every day" |
| €1 coin weight | **7.50 g** | | ECB https://www.ecb.europa.eu/euro/coins/1euro/html/index.en.html | ✔1 FLAG |
| Pile if all €1 coins | **13,950 kg ≈ 14 t** | 1.86M × 7.5 g | arithmetic; the real mix has smaller coins, so the real pile is heavier | assumption on screen |
| Car | 4,354 lb (1,975 kg), average new US vehicle MY2024 | 13,950 ÷ 1,975 = 7.06 | EPA Automotive Trends 2025 https://www.epa.gov/automotive-trends/highlights-automotive-trends-report | ✔ → "as heavy as seven cars" |
| Who gets it | Caritas Roma (Catholic charity: food help, soup kitchens) | | Wanted in Rome https://www.wantedinrome.com/news/what-does-rome-do-with-all-the-trevi-fountain-coins.html ; Al Jazeera 2024 https://www.aljazeera.com/gallery/2024/3/7/what-happens-to-the-coins-tossed-into-romes-trevi-fountain | ✔2 |
| Gate fee | **€2** to reach the basin, from **2 Feb 2026** (residents free) | | Turismo Roma https://turismoroma.it/en/node/168455 ; Euronews 2026-02-02 https://www.euronews.com/2026/02/02/rome-tourists-will-have-to-pay-to-get-up-close-to-the-trevi-fountain-next-year | ✔2 |
| Gate estimate | **~€6 million a year** | 6 ÷ 1.86 = 3.23 | Il Sole 24 Ore https://en.ilsole24ore.com/art/trevi-fountain-payment-tourists-will-yield-6-million-a-year-AIWacADB | ✔1 (estimate) → "the city thinks" |
| 2026 so far | Jan–Sep 2026 euro coins €174K below 2025 | | search extract, source unclear | ✘ not voiced |

## Python check (pasted output)
```
trevi/day 5096 kg if 1-euro 13950.0 cars 7.06 gate/coins 3.23
```
One-liner: `py -c "t=1.86e6;print(round(t/365),t*7.5/1000,round(t*7.5/1000/(4354*0.45359237),2),round(6e6/t,2))"` → `5096 13950.0 7.06 3.23`

## Loop chain
STAKES: one coin, a wish, "what if you kept them all" → QUESTION: how much? → PAYOFF 1: €1.86M, 14 t → HEAD FAKE: "so the city gets rich" → snap: charity feeds families → RE-HOOK: the twist → €2 gate ≈ €6M (3×) → CALLBACK: pay before you wish → CTA.
Urgency: the coin in mid-air in slow motion; a ticket turnstile; a "SWEEP DAY" sign.

## Safe vs not
Safe: "last year about 1.86 million euros", "the city thinks the gate brings about six million". Not safe: "the city keeps the coins" (it doesn't); an exact sweep schedule (reports vary) — script says only "workers sweep"; the old "D'Artagnan" coin-fisher story (not sourced here).

## Score
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 1 (travel/share; 2026 gate fee) = **11/12**
