# What if you signed Shohei Ohtani's $700 million deal?
What If · Deal math (wait-to-get-paid twist) · compiled 2026-11-29 for 2026-12-01 · target ~57 s · script 180 words, grade 3.0

**Access note:** contract terms from several outlets (CBS Sports, NBC Sports, Yahoo/USA Today, FanGraphs, CBC) via search extracts; MLB labor facts from MLB.com / ESPN / CBS / ABC7 extracts; Forbes 2026 list via Forbes Australia + Adnkronos extracts. **Peg:** the MLB labor deal expires **Dec 1, 2026, 11:59 pm ET** (lockout widely expected), so this publishes into that news. Re-check the status the day you voice; if a deal is signed, change "players are fighting to" → "players just fought to", or cut that beat.

**Why this one:** a star everyone knows, a giant number, and twists a kid gets: he waits for 97% of it; rising prices shrink it; and he barely needs the salary (ads pay ~60× more). The closing beat ties to the live labor fight. A real person, but nothing negative is claimed. What If, so no photo needed; use a generic "star player" character in blue without team logos (no MLB/Dodgers marks).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Contract | **$700M / 10 years** (Dec 2023) | | CBS Sports https://www.cbssports.com/mlb/news/shohei-ohtani-contract-deferrals-drop-annual-salary-to-2-million-on-massive-700-million-dodgers-deal ; Yahoo/USA Today https://sports.yahoo.com/shohei-ohtani-massive-700-million-005036364.html | ✔2 |
| Paid while playing | **$2M/yr** (2024–2033) | (700 − 680) ÷ 10 | same | ✔2 |
| Deferred | **$680M**, no interest, **$68M every July 1, 2034–2043** | 680 ÷ 10 | NBC Sports https://www.nbcsports.com/mlb/news/ohtanis-dodgers-contract-has-680-million-deferred-lowering-tax-value-to-46-million-annually | ✔2 |
| Age at last check | **48** (born 1994-07-05; last payment 2043-07-01) | | arithmetic; birth date widely published | ✔ |
| Value today | **~$460M** (FanGraphs $460.8M; MLB tax value ~$46M/yr) | | FanGraphs https://blogs.fangraphs.com/shohei-ohani-is-deferring-97-of-his-contract ; USA Today | ✔2 |
| Off-field pay | **~$125M** (Forbes 2026, 12 months to May 2026; total $127.6M) | | Forbes https://www.forbes.com.au/news/sport/the-worlds-10-highest-paid-athletes-2026/ ; Adnkronos https://english.adnkronos.com/2026/05/23/ohtani-ranks-5th-in-forbes-list-of-highest-paid-athletes/ | ✔2 (Forbes estimate) |
| Days of ads = a year of salary | **5.8 days** | 2 ÷ 125 × 365 | arithmetic | → "about six days" |
| MLB minimum 2026 | $780,000 | | MLB.com https://www.mlb.com/news/mlb-cba-proposal-addresses-minimum-salary-free-agency | ✔ (not voiced) |
| Union ask | **$1.5M minimum** for 2027 | 1.5 ÷ 2 = 0.75 | ABC7 https://abc7ny.com/post/major-league-baseball-players-ask-expanded-free-agency-salary-arbitration-rights-almost-doubling-minimum/19187280/ ; ESPN | ✔2 → "almost what Ohtani gets" |
| Labor deal expiry | **2026-12-01 11:59 pm ET** | | CBS Sports https://cbssports.com/mlb/news/mlb-cba-negotiations-timeline-2026 ; ESPN | ✔2 |

## Python check (pasted output)
```
ohtani 20 2.0 68.0 age 2043-07-01 48 days of ads 5.8 1.5/2 0.75
```
One-liner: `py -c "print((700-680)/10,680/10,2043-1994-1,round(2/125*365,1))"` → `2.0 68.0 48 5.8`

## Loop chain
STAKES: $700M but only $2M a year → QUESTION: where's the rest? → PAYOFF 1: he waits; $68M a year until he's 48 → HEAD FAKE: "$700M" → snap: really ~$460M → RE-HOOK: so why take it? → PAYOFF 2: ads $125M, six days = a season's pay → TWIST/callback: rookies may soon make almost his salary → CTA.
Urgency: a scoreboard countdown "PAYDAY 2034", calendar pages flying.

## Safe vs not
Safe: all the above with "about". Not safe: "biggest deal in history" (Juan Soto's $765M passed it in Dec 2024, so the script says "one of the biggest"); tax-dodge claims (California tax talk is speculation, leave out); Dodgers/MLB logos on screen.

## Score
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 2 (MLB lockout deadline Dec 1) = **12/12**
