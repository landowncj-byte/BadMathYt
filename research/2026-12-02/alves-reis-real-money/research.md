# Alves Reis — the man who got real money printed
Decoded · Spot the Tell (two bills, one number) · compiled 2026-11-29 for 2026-12-02 · target ~57 s · script 185 words, grade 1.8

**Access note:** read: Wikipedia (Alves dos Reis; cites Bull 1997 and Armstrong-Fleming 2007 in BHS Portugal reports, Bloom 1962 *The Man Who Stole Portugal*, *Banco de Portugal v Waterlow* [1932] AC 452, Wigan LSE 2004), BHS Portugal article summary page. Search snippets: amusingplanet, PMG, Spink, Portugal Resident (forged letters + notarised fake contract, duplicate serial numbers). BAILII judgment refused (403). ✔2 = two independent or primary · ✔1 = one · ⚠ = conflict.

**Photo (rule 118):** "Alves dos Reis.png", c. 1925, **public domain** (anonymous work, >70 years). https://commons.wikimedia.org/wiki/File:Alves_dos_Reis.png · Author: unknown (source blog domafonsohenriques.blogs.sapo.pt) · **808 × 986 px**. Credit: "Photo: c. 1925, public domain, via Wikimedia Commons". ⚠ anonymous-work PD rests on the Commons tag — check the file page before use. Bonus PD asset: the real 500-escudo "Vasco da Gama" note: https://commons.wikimedia.org/wiki/File:Quinhentos_Escudos,_1922_-_Emiss%C3%A3o_Alves_dos_Reis.png (Banco de Portugal, PD, 784 × 460).

**Grandma test:** passes on the twist alone — "he faked nothing but the paperwork, the money was real".

**Share reason:** "send this to the friend who checks every bill" — tell is visual (two identical serial numbers). No news peg.

## Story beats
1. Artur Virgílio Alves Reis (1896–1955), Lisbon. Before going to Angola (1916) he forged a diploma from a non-existent Oxford "Polytechnic School of Engineering".
2. 1924–25: with forged letters/contract in the Bank of Portugal's name (notarised, translated), he got **Waterlow & Sons** in London — the bank's own printer — to print 500-escudo notes on the **official plates** (BHS: "using official plates it already held").
3. 200,000 notes × 500 escudos = 100M escudos (~0.88% of GDP; Wiki). ⚠ one Portuguese source says 580,000 notes total. By end 1925, notes worth **£1,007,963** in circulation.
4. He kept ~25%; founded his own bank (Banco Angola e Metropole) to put the notes into the economy.
5. Dec 1925: a Porto teller grew suspicious; notes with **duplicate serial numbers** were found; *O Século* broke the story Dec 5; bank assets seized Dec 6; Reis arrested days later, aged 28.
6. Tried May 1930, **20 years**; released May 1945. 1932 House of Lords: Waterlow pays Banco de Portugal £610,392.

## Story loop (rule 119)
STAKES: almost $5M of brand-new money, every bill real. · QUESTION: how? (and: was it his?) · HEAD FAKE: a man with a fake diploma → but the money is real, from the real printer · RE-HOOK: "But was it his? No. Only the letters were fake." → spends it, opens his own bank → two bills with one number. · CALLBACK: every bill was real; the only fake thing was him.
Urgency on screen: printing-press counter of bills rolling off; a "SERIAL No." close-up that later shows two matching numbers.

## Number spine + check
| Figure | Exact value | Source | Grade |
|---|---|---|---|
| Notes in circulation by end 1925 | £1,007,963 | Wikipedia (Bull 1997) | ✔1 |
| In dollars then | £1,007,963 × $4.86 = **$4,898,700** | arithmetic; $4.86 = 1925 gold-standard parity (from memory ⚠) | → "almost five million dollars" |
| Printed | 200,000 × 500 esc = 100M escudos | Wikipedia; amusingplanet snippet | ⚠ 580,000 in one source — not voiced |
| Printer | Waterlow & Sons, official plates | Wikipedia; BHS summary | ✔2 |
| Tell | duplicate serial numbers | Wikipedia; PMG/Spink snippets | ✔2 |
| Sentence | 20 years (1930) | Wikipedia | ✔1 ⚠ recheck in Bull/Bloom |
| Fake diploma | Oxford "Polytechnic School of Engineering" | Wikipedia | ✔1 → "a top school in England" |

Python check:
```
py -c "print(round(1007963*4.86), round(200000*500/1e6), round(1007963*4.83))"
4898700 100 4868461
```

## Convictions
- **Alves Reis** — convicted May 1930 (Lisbon), 20 years. "Fake letters", "tricked the printer", "prison" safe.
- Co-conspirators (Marang, Hennies, Bandeira) — not named. Waterlow & Sons — victim of the trick, found liable civilly in 1932; don't call them crooks.

## Safe to say vs not
Safe: "every single bill was real" (genuine plates/printer; legally unauthorised) · "Only the letters were fake." · "someone found two bills with the same number."
Not safe: an exact note count; "he stole Portugal" as fact; "caused the 1926 coup" (contested, not voiced); a modern-dollar figure (not computed with a sourced index).

## Pronunciation
Alves Reis = **AL-vesh RAYSH** · Waterlow (not voiced) · Portugal = **POR-chuh-gul**

## Score (PIPELINE-V3 §1)
Hook 2 · Acted 2 · True 1 (one main secondary source; conversion from memory) · Fresh 2 · Twist 2 (real money, fake paperwork) · Peg/share 1 = **10/12**

## Sources
Wikipedia https://en.wikipedia.org/wiki/Alves_dos_Reis ; Bull 1997 (BHS) https://www.bhsportugal.org/library/articles/alves-reis-and-the-portuguese-bank-note-scandal-of-1925 ; Armstrong-Fleming 2007 https://www.bhsportugal.org/library/articles/the-portuguese-banknote-case ; PMG https://www.pmgnotes.com/news/article/7138/The-Portuguese-Bank-Note-Crisis-of-1925/ ; amusingplanet https://www.amusingplanet.com/2023/08/the-portuguese-bank-note-scandal-of-1925.html ; LSE wp https://www.lse.ac.uk/asset-library/information/wp8204.pdf (not opened) ; Photo https://commons.wikimedia.org/wiki/File:Alves_dos_Reis.png


## Fact check 2026-11-29
| Claim | Verdict | Source |
|---|---|---|
| Fake "top school in England" paper | OK (forged Oxford "Polytechnic School of Engineering" diploma) | https://en.wikipedia.org/wiki/Alves_dos_Reis ; https://www.damninteresting.com/devouring-the-heart-of-portugal/ |
| Fake letters to the bank's own London printer; real plates, paper, ink | OK (Waterlow & Sons, official plates) | https://www.bhsportugal.org/library/articles/the-portuguese-banknote-case |
| "almost five million dollars ... printed" | CHANGED. Print totals conflict: 200,000 notes = 100M escudos (Wikipedia, amusingplanet) vs about 580,000 notes = 290M escudos (Damn Interesting). Only the 1,007,963 pounds that reached circulation by end 1925 is sourced (Wikipedia). At 1925 sterling of about $4.76-4.86 that is $4.8-4.9M. No source gives a dollar figure itself, so "almost five million" is an estimate. Script now says he "slipped almost five million dollars ... into his country". | https://en.wikipedia.org/wiki/Alves_dos_Reis ; https://www.nber.org/chapters/c5944.pdf (rate context) |
| Opened his own bank | OK (Banco de Angola e Metropole, June 1925) | Wikipedia |
| Two bills with the same number exposed it | OK (duplicate serials found at Porto, Dec 1925) | Wikipedia |
| Twenty years | OK (May 1930) | https://www.pmgnotes.com/news/article/7138/The-Portuguese-Bank-Note-Crisis-of-1925/ |
| Photo is public domain | NOT FULLY CONFIRMED. Commons: author unknown, c. 1925, PD in country of origin plus CC PD Mark; page says a US PD tag is still needed and warns Mexico (100 yr) and Jamaica (95 yr) terms may apply. Probably US-PD if published before 1931 (not verified). Low risk but unconfirmed; the Bank of Portugal note image is the safer alternative. | https://commons.wikimedia.org/wiki/File:Alves_dos_Reis.png |
