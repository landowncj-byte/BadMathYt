# What if you could buy Alaska for two cents an acre?
What If · Then vs now (price vs the yearly checks) · compiled 2026-11-29 for 2026-12-02 · target ~57 s · script 184 words, grade 3.0

**Access note:** opened: US State Dept Office of the Historian "Purchase of Alaska, 1867" ($7.2M; Seward; "Seward's Folly"); Alaska Dept of Revenue PFD Division "Summary of Dividend Applications & Payments" (per-year amount, applications paid, total disbursed, 1982–2025); Minneapolis Fed CPI 1800– table (1867 = 42, 2025 = 967.5, 1967 = 100; pre-1913 values are estimates). Search extracts: National Archives Alaska check page ("less than 2 cents an acre… nearly 600,000 square miles"), Britannica ("about two cents per acre"). ✔ = primary · ✔1 = one source · FLAG.

**Why this one:** a famous "dumb deal" with a twist almost nobody knows: the state now pays its residents more every year than the whole land cost — even after inflation. "Send this to your friend in Alaska." Peg: the PFD is paid each October; the 2026 amount is not yet on the state page (FLAG: recheck — if 2026 is posted, swap in).

## Number spine
| Figure | Exact value | Working | Source | Grade |
|---|---|---|---|---|
| Price | **$7.2M**, treaty Mar 30, 1867 | | history.state.gov https://history.state.gov/milestones/1866-1898/alaska-purchase ; archives.gov check page | ✔2 |
| Nickname | "Seward's Folly" | | history.state.gov | ✔ |
| Per acre | **< 2¢** | 600,000 sq mi × 640 = 384,000,000 acres; 7.2M ÷ 384M = **1.875¢** | National Archives https://www.archives.gov/milestone-documents/check-for-the-purchase-of-alaska ; Britannica | ✔2 → "less than two cents for each acre" |
| Acre vs football field | 43,560 sq ft vs 360 × 160 ft = 57,600 sq ft | 0.76 of a field incl. end zones | standard definitions (FLAG: not opened this session; NFL field size used in field-vs-court) | → "a bit smaller than a football field" |
| In today's money | **$165.9M** (2025 $) | 7.2M × 967.5 ÷ 42 | Minneapolis Fed https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1800- | ✔ (pre-1913 CPI is an estimate) → "about one hundred sixty six million dollars" |
| Check per person (2025) | **$1,000** | | Alaska PFD https://pfd.alaska.gov/division-info/summary-of-dividend-applications-payments | ✔ primary → "In one recent year, each check was one thousand dollars" |
| Checks paid (2025) | **618,863** applications, **$619,648,403.43** | | same | ✔ → "about six hundred twenty million dollars" |
| vs price | 86.1× nominal; **3.74×** in today's money | 619.6M ÷ 7.2M; ÷ 165.9M | arithmetic | → "almost four times… even in today's money" |
| Other years | 2024: $1,702 (total $1.06B, 147.6×); 2022: $3,284 ($2.06B) | | same | not voiced (2025 is the low year — so "almost four times" is conservative) |
| Oil | PFD is paid from the Alaska Permanent Fund, built from oil money | | pfd.alaska.gov (general) | ✔1 FLAG → "Oil was found in Alaska." |

## Python check (pasted output)
```
py -c "acres=600000*640;print('acres',acres,'cents/acre',round(7.2e6/acres*100,3),'pfd2025',619648403.43,'x',round(619648403.43/7.2e6,1),'today$',round(7.2e6*967.5/42/1e6,1),'x real',round(619648403.43/(7.2e6*967.5/42),2),'2024x',round(1062880278/7.2e6,1),'2022x',round(2055495008/7.2e6,1))"
acres 384000000 cents/acre 1.875 pfd2025 619648403.43 x 86.1 today$ 165.9 x real 3.74 2024x 147.6 2022x 285.5
py -c "print(43560/(360*160))"   # 0.756
```

## Loop chain
STAKES: Seward pays $7.2M and the country laughs ("Seward's folly") → QUESTION: was it a dumb deal? → HEAD FAKE: "$7.2M was a lot back then" → ~$166M today, still cheap → RE-HOOK/TWIST: oil → the state mails every resident a check every year → PAYOFF: $1,000 each, ~$620M in one year = almost 4× the whole price even in today's money → CALLBACK: "The folly pays out every fall." → CTA.
Urgency: an "LAUGHING" crowd meter in 1867; a check counter racing past the $7.2M (then $166M) line.

## Safe vs not
Safe: "almost every person who lives there" (PFD needs a full year of residency; most residents qualify) · "In one recent year" (2025) · "That's even in today's money." Not safe: "Alaska makes $X a year" (we only voice the checks) · political takes on the PFD amount · "Russia was dumb". No financial advice; the CTA is a story question.

## Score
Hook 2 · Acted 2 · True 2 · Fresh 2 · Twist 2 · Peg 1 (PFD in October; share to Alaskans) = **11/12**


## Fact check 2026-11-29
| Claim | Verdict | Source |
|---|---|---|
| $7 million (actual $7.2M); under two cents an acre | OK | https://www.archives.gov/milestone-documents/check-for-the-purchase-of-alaska |
| About $166M in today's money | OK (Minneapolis Fed CPI: 1867 = 42 (estimate), 2025 = 967.5; 7.2M x 967.5 / 42 = $165.9M) | https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1800- |
| 2026 PFD | 2026 is $1,000 dividend plus $200 energy relief = $1,200 (PFD site and Alaska news). Not yet in the PFD payment table. Script uses 2025 ("one recent year": $1,000; 618,863 paid; $619.6M), still true, so no swap. | https://pfd.alaska.gov/division-info/summary-of-dividend-applications-payments ; https://pfd.alaska.gov/ |
| About $620M; almost four times in today's money | OK (3.74x) | PFD table + arithmetic |
| "almost every person who lives there" | CHANGED to "most people who live there" (618,863 paid; not everyone qualifies) | PFD table |
| Acre a bit smaller than a football field | OK (43,560 sq ft vs 48,000-57,600) | standard definitions (not re-opened) |
| Oil money funds it | OK in general terms (Permanent Fund built from oil revenue) | pfd.alaska.gov |
