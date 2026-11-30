# What if you only paid the gym when you went?
What If · Price per visit (head fake: "it's only seventy a month") · compiled 2026-11-29 for 2026-12-02 · target ~55 s · script 180 words, grade 2.9

**Access note:** opened: AEA page for DellaVigna & Malmendier, "Paying Not to Go to the Gym", *American Economic Review* 96(3), June 2006, pp. 694–719, DOI 10.1257/aer.96.3.694 (abstract quoted). Full paper not opened. ✔ = primary.

**Why this one:** January-resolution peg (post it the last week of December / first week of January); everyone has a gym membership they don't use; the twist is a real study, not a guess. Different from forgotten-subscriptions (that was many small subs; this is one contract and a per-visit price).

## The game
- Members on a flat monthly contract of **over $70** went **4.3 times a month** → paid **more than $17 per visit** (study's own figure).
- The same gyms sold a **10-visit pass at $10 a visit**.
- They forgo **about $600** each over their membership.
- Monthly members were **17% more likely** to stay enrolled beyond one year (vs annual contract).
- Data: three US health clubs (paper: 1997–2002 — FLAG from memory; the abstract doesn't state years).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Monthly fee | "over $70" | | AER 2006 abstract https://www.aeaweb.org/articles?id=10.1257/aer.96.3.694 | ✔ primary → Jen pays "seventy dollars a month" |
| Visits | 4.3 / month | | same | ✔ → "about four times a month" |
| Per visit | "more than $17" | $70 ÷ 4.3 = $16.28 at exactly $70; the fee was **over** $70, so the paper's $17+ stands | same + arithmetic | ✔ → "more than seventeen dollars" |
| Pass | $10 / visit | | same | ✔ |
| Extra per visit | $7+ | 17 − 10 | arithmetic | ✔ → "seven dollars extra" |
| Lost | ~$600 per member over the membership | | same | ✔ → "about six hundred dollars" |
| Stay longer | 17% more likely past one year | | same | ✔ → "more likely to keep paying after a whole year" |
| A year at 4.3 visits | 51.6 visits: $840 monthly vs $516 by pass | 70×12; 51.6×10 | arithmetic | not voiced (illustration only) |

## Python check (pasted output)
```
py -c "print('gym 70/4.3',round(70/4.3,2),'save/visit',17-10,'yr visits',round(4.3*12,1),'yr fee',70*12,'pass cost',round(4.3*12*10))"
gym 70/4.3 16.28 save/visit 7 yr visits 51.6 yr fee 840 pass cost 516
```

## Loop chain
STAKES: Jen's $70 a month and her "this is the year" promise → QUESTION: what does one visit really cost? → HEAD FAKE: "$17, sounds fine" → snap: the 10-visit card was $10 → RE-HOOK: they went less than they thought, $600 gone → TWIST: they also stayed longer → CALLBACK: "the best gym member is the one who does not come" → CTA.
Urgency: a calendar on the gym wall with only four X's; a "COST PER VISIT" meter rising each day she skips.

## Safe vs not
Safe: "A big study looked at real gym members." · "each person lost about six hundred dollars" (study: "forgo savings of $600"). Not safe: naming a real gym chain; "gyms scam you"; telling viewers to cancel (no advice — the CTA asks how often they went). The data are old — say "a big study", no year.

## Score
Hook 2 · Acted 1 (gym, punch card, calendar — fewer giant props) · True 2 · Fresh 2 · Twist 2 · Peg 2 (New Year's resolutions) = **11/12**


## Fact check 2026-11-29
All numbers OK against the AER abstract (7,752 members, three US health clubs): monthly-fee members paying over $70 attend 4.3 times a month; pay more than $17 per expected visit vs $10 per visit on a 10-visit pass; forgo about $600; monthly-contract members are 17% more likely to stay enrolled beyond one year (versus annual-contract members). "Went less than they thought" matches the paper's overconfidence finding. No script change.
Source: https://www.aeaweb.org/articles?id=10.1257/aer.96.3.694 (abstract only; full paper not opened).
