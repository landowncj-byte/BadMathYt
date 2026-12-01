# Wave 2 sources (checked 2026-12-01)

Method: WebSearch + WebFetch on 2026-12-01. Search summaries carried most of the evidence; direct fetches of usmint.gov, uscurrency.gov, forbes.com and megamillions.com figures failed or were blank, noted below. All arithmetic recomputed in node (floating point), not copied from IDEAS.md.

## Shared constants
- $100 bill: 1 g (bep.gov/currency/faqs). 0.0043 in = 0.109 mm thick, 6.14 x 2.61 in (archived BEP/MoneyFactory FAQ, webarchive 2004; the live BEP FAQ confirms weight, not thickness; fine for 0.11 mm). Volume 156 x 66 x 0.11 = 1,132.6 mm3.
- Coins (usmint.gov/learn/coin-specifications, via search summary; direct fetch 403): cent 2.50 g, 19.05 mm, 1.52 mm; $1 Native American 8.10 g, 26.49 mm, 2.00 mm (usmint.gov Native American $1 pages); nickel 5.00 g, 21.21 mm, 1.95 mm; dime 2.268 g, 17.91 mm, 1.35 mm; quarter 5.67 g, 24.26 mm, 1.75 mm.
- Burj Khalifa 828 m (guinnessworldrecords.com Burj Khalifa page; Emaar). Giraffe up to about 5.5 m (britannica.com giraffe; Guinness tallest living animal). Eiffel Tower dropped (sources disagree 300 / 312 / 324 / 330 m).

## 1. lottery_cash_live (IDEAS #2)
| Number | Value | Source (date) | Status |
|---|---|---|---|
| Jackpot | $700M | megamillions.com news headline "Mega Millions Sails Into December With a $700 Million Jackpot!" (2026-12-01, primary, headline only); thetelegraph.com/news/article/mega-millions-700-million-jackpot-22556434.php (about 2026-11-28) | confirmed |
| Cash option | $296.8M | archyde.com "Mega Millions Jackpot Reaches $700 Million; Cash Option $296.8 Million"; search summary of the Telegraph/Hearst article (cash $296.8M, next draw Tue Dec 1, no winner since Jul 28 $800M); IDEAS' Forbes 2026-11-29 snippet (page blocked) | two outlets plus IDEAS' Forbes; megamillions.com home page did not print the number. Treat as confirmed with a note |
| Previous draw | $673M, cash $282.6M, Fri Nov 27 no winner | yahoo.com "No Mega Millions winner again. Jackpot soars to $673M for Black Friday drawing" | context only |
| Annuity rule | 30 payments, each 5% bigger, first about 1.5% of the jackpot | megamillions.com FAQ via search; fortune.com 2023-07-31; AARP; NBC | confirmed |

Math: first check 700M / 66.4388 = $10,536,005 (IDEAS $10.54M, correct); last check $43,367,623; 700M / 100 = 7M bills = 770 m (93% of Burj), 7 t; cash tower 2,968,000 bills = 326.5 m, 2.97 t; first-check stack 105,360 bills = 11.6 m; 296.8 / 10.536 = 28.2x.
Changes vs IDEAS: (1) break-even 5.4% (IDEAS, "verify") recomputed as 5.46% for 30 start-of-year payments; voiced "five and a half". (2) Dropped "$296.8M x 1.07^30 = $2.26B" because it compares an invested lump sum with unspent checks. (3) Hook rewritten as "a $700 million jackpot" style (no "tonight"). (4) Flip reframed from "cash invests to $2.26B" to "today you hold 28x more than the first check; the big tower arrives one slice a year". (5) 24% withholding left out of the voice (card only). Cameo LeBron Fames used, no claims. Not financial advice; no line encourages play. Risk: if the Dec 1 draw has a winner the jackpot resets; the script still reads true ("a jackpot this size"), but the headline numbers on the signs should say "RECENT JACKPOT" if posted after a win. Cash value moves every draw.

## 2. concert_booths_live (IDEAS #3)
| Number | Value | Source (date) | Status |
|---|---|---|---|
| The Weeknd tour gross | over $1.3B | au.variety.com/?p=42330 (2026-11-05, Live Nation); hotnewhiphop.com/1015819 (2026-11-06) | confirmed (2 outlets, Live Nation source) |
| The Weeknd tickets | over 9M, 176 shows, 67 cities | same | confirmed |
| Earlier checkpoints | $1.004B / 7.55M / 153 dates (Live Nation 2025-11-20: clickorlando.com, news.pollstar.com/2025/11/20); $1.07B (Pollstar 2026-09-21) | stale, replaced by the final tally |
| Bad Bunny gross | $467.5M, 55 shows | musicbusinessworldwide.com (2026-07-28, Billboard Boxscore); intix.org/news/11557482 (2026-07-29, Billboard 2026-07-24) | confirmed (Billboard, republished twice) |
| Bad Bunny tickets | 3.1M (rounded) | same; Pollstar interim 3,109,459 | confirmed |
| Pollstar interim | $438,634,180 with last two nights unreported | news.pollstar.com (2026-09-22) via search summary; Pollstar wrap 2026-08-24 "over $438M" | superseded |

Math: $467.5M / 3.1M = $150.81; $1.3B / 9M = $144.44; difference $6.37; piles 4,675,000 bills = 514 m, 4.7 t and 13,000,000 bills = 1,430 m, 13 t; 1,300 / 467.5 = 2.78x; 9 / 3.1 = 2.9x; break-even price 1.3B / 3.1M = $419.35 (voiced $420 = $1.302B).
Changes vs IDEAS: IDEAS used Pollstar interim ($438.6M) and the Nov 2025 Weeknd checkpoint ($1.004B / 7.55M); both replaced with final tallies. Per-ticket numbers moved ($141.48 / $132.98 became $150.81 / $144.44), the gap shrank from 6% to 4%, pile ratio went 2.29x to 2.78x, break-even tickets 7.1M to 8.6M. The Weeknd "$1.3B" in IDEAS ("needs checking") is confirmed. Caveat card added: whole tours of different lengths (176 vs 55 shows). The numbers are "over/about" because both outlets round; the pile ratio could differ a few percent. No claims about either artist.

## 3. gas_jug_live (IDEAS #4)
| Number | Value | Source (date) | Status |
|---|---|---|---|
| AAA national average regular | $3.4889 | gasprices.aaa.com (read 2026-12-01, "as of 12/1/26") | confirmed, primary |
| Year ago / month ago | $3.0007 / $4.1732 | same page | confirmed |
| Coin specs | see shared constants | usmint.gov | confirmed (via search summary) |

Math: penny 433.2 mm3, dollar coin 1,102.3 mm3 (ratio 2.54); 64% fill: 5,591 pennies = $55.91, 2,198 dollar coins = $2,198; 39.3x; gas 16.0 gallons vs 630 gallons; 42 tanks (15 gal assumption); jug weights 13.98 kg (30.8 lb) and 17.8 kg (39.2 lb).
Changes vs IDEAS: gas price $3.81 (Nov 16, snippet) replaced by AAA primary $3.4889 (gas fell 42 cents in a month); perfect packing (8,737 pennies = $87, 3,432 coins = $3,432, 900 gallons) replaced by 64% fill (5,591 / 2,198 / 630 gallons); ratio 39x unchanged; "22.9 gallons" became 16 gallons. Tank size and the 64% fill are story assumptions on format.md. Pat Mahomie cameo has no number (IDEAS "$63M+" was unverified and not used).

## 4. carry_limit_live (IDEAS #5)
| Number | Value | Source (date) | Status |
|---|---|---|---|
| Prize | $250,000 | kursiv.media/?p=2144055 (2026-11-16); ibtimes.com.au real-life Hunger Games story; benzinga.com ($250,000 challenge). Video posted Nov 14 2026, 24 former contestants | confirmed by 2 secondary outlets; no primary page read |
| Penny 2.5 g, bill 1 g | | usmint.gov, bep.gov | confirmed |

Math: $1M in pennies = 1e8 coins = 250 t = 12.5 truckloads at 20 t (assumption); 25 kg carry = 10,000 pennies = $100; $250,000 = 2,500 bills = 2.5 kg, 27.5 cm stack, 2.83 L; 2,500x; ties at 2,500 trips = 41.7 h at a trip a minute; 10,000 trips = 6.9 days.
Changes vs IDEAS: math was right; added a 60-second shot clock, trip ladder (10 / 100 / 2,500 trips) for the "when would A win" beat and the 42-hour tie. The winner of the real video is private and unnamed everywhere. IDEAS flagged "single secondary source"; now three outlets agree on $250,000. The $1M pennies option is a hypothetical, not the real prize.

## Could not confirm
- Mega Millions $296.8M cash on megamillions.com itself (page blank for numbers); two outlets plus IDEAS' Forbes snippet agree.
- Exact Weeknd and Bad Bunny ticket counts (both rounded by sources).
- Bill thickness on a current BEP page (archived 2004 FAQ only); usmint.gov coin table via search summary only.
- Truck payload (20 t), carry limit (25 kg), 15-gallon tank, 64% jug fill: story assumptions, labelled.
