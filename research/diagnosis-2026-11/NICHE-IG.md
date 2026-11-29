# Instagram niche study: what money reels that work do differently (2026-11-29)

Study only. Nothing here is a script or footage to reuse. We take patterns, not words or clips.

## 1. Method

**Sample.** 98 reels from 11 money creators. The data is in `niche/instagram.csv`; `niche/instagram_excluded.csv` holds the 103 rows left out: pinned reels, off-topic reels, and the creators dropped to stay near 100.

| Creator | Followers | Reels | Median views | Views per follower | Format |
|---|---|---|---|---|---|
| financewithsharan | 2.9M | 9 | 259K | 0.09 | face, studio explainer / interview clips |
| herfirst100k | 2.2M | 9 | 65K | 0.03 | face, memes + explainers + trial reels |
| humphreytalks | 907K | 12 | 85K | 0.09 | face, on-location explainer with graphics |
| personalfinanceclub | 697K | 12 | 56K | 0.08 | face/podcast + screenshots |
| scammerpayback | 641K | 5 | 160K | 0.25 | face/screen, scam stories |
| georgekamel | 430K | 8 | 46K | 0.11 | face, street interviews / clips |
| moneyguyshow | 153K | 9 | 12K | 0.08 | podcast clips |
| andreijikh | 132K | 8 | 131K | 0.99 | face, money stories / reactions (older posts) |
| economicsexplained | 19K | 11 | 5.4K | 0.28 | **faceless**, stock footage + header band |
| fern.tv | 5.6K | 3 | 38K | 6.8 | **faceless**, documentary story (the 3-part "Biggest Fraud on TV") |
| howmoneyworks | 2.1K | 12 | 266 | 0.13 | face, advice (closest to our size) |

**How the data was collected**
- **Views.** Logged-out public `/<handle>/reels/` pages in the built-in browser. The grid shows each reel's play count. We read the page text and links only.
- **Likes, comments, date, caption.** `yt-dlp -j` per reel, without login.
- **Duration.** `ffprobe` on the media URL yt-dlp returned. yt-dlp leaves duration empty for Instagram.
- **Pinned reels removed.** These are the first 3 grid tiles when they are older than the 4th: 17 found. They are months to years old and carry all-time view counts.
- **Two measures of a hit.**
  - *views ÷ followers.*
  - *outlier* = views ÷ that creator's median views. This takes the creator's audience size out. It is the main "hit vs flop" measure here, because views follow followers closely (log-log r = 0.69).
- **Deep read: 10 tops and 10 bottoms by outlier, at most 2 per creator.**
  - Each was downloaded to `niche/instagram/<id>/` and run through `pace.py` (output in `niche/instagram/pace/`).
  - Each was transcribed with faster-whisper (`<id>/transcript.json`, with word times, WPM and full text).
  - The opening sheet of each was read by eye.
  - A bonus faceless fraud story (fern.tv `C7hMSVSs0-w`) was added for comparison.

**What Instagram blocked or limited (no login, no cookies used)**
- Search, hashtag pages and Explore all hit the login wall, so reels could not be found by topic on Instagram itself. Creators were found by testing known handles instead. About 15 handles were wrong people or "profile isn't available": magnatesmedia, coffeezilla, kitboga, pleasantgreen, patrickboyle, and others.
- A logged-out profile shows only the **latest 12 reels**, and a sign-up popup has to be closed. Scrolling loads nothing more, so each creator gives 12 recent reels at most.
- The view count appears **only** on the profile grid tile. The single-reel page and yt-dlp show likes and comments but not plays.
- Instagram's private JSON profile endpoint was not used; it was blocked for this session. Everything here comes from what the logged-out page displays.
- Web search does not index Instagram reels. Every `site:instagram.com/reel` + topic query returned only blogs.
- One reel (`Cnzc6hwuSxi`) is served with no audio track (its music was removed), so it has no transcript.

**Caveats**
- The sample is mostly face-led personal finance, because that is who is findable.
- True scam-story accounts on Instagram were scarce. Fraud content shows up inside bigger channels.
- Reels posted in the last 48 hours are still growing.
- The top hit (`DgJE4OtPDhP`) is a paid Netflix partnership (#NetflixPartner) and may have been boosted.

## 2. The numbers

**Followers drive raw views.**
- Log views vs log followers: r = 0.69.
- Views per follower by creator size:
  - 10K–200K followers: median 0.27.
  - Over 200K: 0.09.
  - Under 10K: 0.14 (howmoneyworks and fern).
- howmoneyworks has 2.1K followers and a 266-view median, the same order as our 133. **Our numbers are not abnormal for our size. They are what an unremarkable reel gets from cold distribution.**
- The proof: herfirst100k (2.2M followers) posted the same 8-second clip 3 times as what look like **trial reels** (shown to non-followers only). They got **209, 228 and 363 views**, while her normal reels get 65K. Even a 2.2M account gets about 200 views when the clip gives a stranger no reason to stop.

**Length is not the lever.** Median outlier by length bucket:

| Length | Reels | Median outlier | Median views per follower |
|---|---|---|---|
| under 15 s | 8 | 0.22 | 0.015 |
| 15–30 s | 10 | 0.90 | 0.11 |
| 30–45 s | 23 | 1.06 | 0.14 |
| 45–60 s | 19 | 1.00 | 0.22 |
| 60–90 s | 28 | **1.21** | 0.11 |
| over 90 s | 10 | 1.00 | 0.11 |

- The overall length correlation (r = 0.48) comes from the under-15 s text-over-B-roll and trial clips. Above 20 s it is r = 0.18.
- 60–90 s does slightly best. Our 35–90 s range is fine.
- The single biggest relative hit in the whole sample is 138 s (`Dd_x4AEIe_m`, 1M views, 18x its creator's median).

**Format.** Face vs faceless shows no difference in outlier (both median 1.0). Faceless story accounts have the best views per follower in the set:
- fern.tv: 6.8 (a 3-part fraud story, 26–42K views per part on 5.6K followers).
- economicsexplained: 0.28.

Faceless is not the problem.

**Caption first line.** A question (n = 32) or a number (n = 27) in the caption makes no difference (median outlier 1.03 and 1.02, vs 1.00). **The caption is not the hook; the first spoken or on-screen line is.**

**Comment-a-word CTA in the caption.** Only 5 recent reels in the main sample use it, too few to judge. The two biggest pinned reels from financewithsharan (6.6M) and from the earlier reference creator do use it.

**Engagement.**
- Top-quartile reels have a slightly higher like rate (1.8% vs 1.5%).
- They do not have a higher comment rate.
- Comments spike only when the reel asks for an easy opinion: `DgK_VWCJBbV` asks for a "hot take" and got 741 comments on 236K views.

## 3. Deep read: top 10 vs bottom 10

Pace columns come from `pace.py`. WPM comes from Whisper. "Music" means the audio is a song and the words are on screen.

### Top 10 (by outlier)

| # | Reel | Views (× creator median) | Length | First frame / first line | WPM | Cuts per 10 s | % moving | Structure / ending |
|---|---|---|---|---|---|---|---|---|
| 1 | herfirst100k `DgJE4OtPDhP` | 2.4M (37x) | 78 s | Green-screen face over a still from a new fraud movie. Top banner "We need to talk about financial frauds". Opens on the movie everyone is talking about, then the real fraudster, with the **$8B** figure by 0:10 | 205 | 1.15 | 90% | Cultural hook → real person → number → "the whole thing was a fraud" → ends with "next time someone asks me about crypto I'll just send them this" (a share prompt said in the story) |
| 2 | personalfinanceclub `Dd_x4AEIe_m` | 1.0M (18x) | 139 s | Podcast two-shot. Line 1: he "bought something worth **$2.5 million**"; overlay says the co-host "slowly realizes he's a scumbag" | 213 | 0.58 | 46% | Shock claim → "trick question" → twist (it is medical debt, bought to forgive it) → banter. 1,429 comments |
| 3 | personalfinanceclub `Df_ZXxHolgO` | 374K (6.7x) | 79 s | Selfie face plus his real brokerage screenshot (**$4.26M, −$102K today**), circled in red. Line 1: "I'm down $100,000 today" | 207 | 0.13 | 99% | Personal loss number → why → calm rule ("stay the course") |
| 4 | andreijikh `DY3sXjzgOEq` | 839K (6.4x) | 39 s | Starts mid-scene: "how much is that ring?" "**$600**" vs "this is a **$10,000** ring". Big yellow/green keyword captions; the ring itself appears at 0:05 | 252 | 1.55 | 90% | Price gap → suspense (is the stone real?) → payoff at the very end (appraisal **$9,500**) |
| 5 | andreijikh `DfXiTb0OVf1` | 480K (3.7x) | 89 s | Horizontal clip: a binder of a complete graded card set ("listed $4.5M" in the caption); reaction first | 168 | 3.71 | 100% | Reveal → reaction → "how much have you spent" |
| 6 | herfirst100k `DgK_VWCJBbV` | 236K (3.6x) | 7 s | Selfie with on-screen text asking for a "hot take" to start an argument at Thanksgiving; music only | music | 0 | 89% | Pure comment bait: 741 comments |
| 7 | economicsexplained `Cnzc6hwuSxi` | 18.7K (3.5x) | 64 s | **Faceless.** Yellow header band "How mining in Nauru caused an obesity epidemic"; bathroom scale; small captions inside the scale dial | (no audio served) | 0.79 | 52% | Paradox title (richest → sickest) → story |
| 8 | georgekamel `DgK1SSavP93` | 152K (3.3x) | 37 s | "THIS OR THAT" card; two hosts walk to a red or green side for each choice (fake vs real tree…) | music | 2.18 | 89% | **A choice game**: a new pair every ~4 s, viewer picks along |
| 9 | humphreytalks `Df5Na8EBlhG` | 259K (3.1x) | 65 s | Holding both membership cards in front of the price sign. Line 1: one costs "**$65 more** — when is it actually worth it?" | 218 | 1.69 | 98% | Decision question → **break-even built on screen ($65 ÷ 2% = $3,250 → $271/mo)** → exceptions (cap, gas, food court) → final two-color card OVER $3,250 → Executive / UNDER → Gold |
| 10 | economicsexplained `CnjyGQFO3_w` | 15.6K (2.9x) | 61 s | **Faceless.** Header "The craziest economic bubble ever?" over torii gates; "1980s" stamped in yellow at 0:05 | 175 | 2.96 | 72% | Superlative question → how big (Japan real estate worth 4x the US) → collapse → "lost decade" |
| + | fern.tv `C7hMSVSs0-w` (faceless bonus) | 41.9K (7.5x followers) | 125 s | Title "The Biggest Fraud on TV" over archive footage; the contestant's name and a lower-third at 0:01 | 98 | 2.80 | 68% | Documentary narration; part 3 of 3; ends on "How did they do it?" (opens the next part) |

### Bottom 10 (by outlier)

| # | Reel | Views (× creator median) | Length | First frame / first line | WPM | Cuts per 10 s | % moving | What's missing |
|---|---|---|---|---|---|---|---|---|
| 1 | herfirst100k `DgLpKTnNqo3` (trial reel, posted 3x) | 228 (0.00x) | 8 s | Eating on a plane; text says her millionaire strategy is "in the caption" | music | 0 | 65% | Nothing happens on screen; the value is somewhere else |
| 2 | herfirst100k `DgI87-_NlLZ` | 1,640 (0.03x) | 8 s | Eating pasta; text "Habits I stole from multi-millionaires" | music | 0 | 100% | Same: a promise with no payoff in the video |
| 3 | financewithsharan `DgUVmahA0XD` | 81K (0.31x) | 72 s | Interview clip starting mid-question on whether to do an MBA | 242 | 4.45 | 79% | Narrow audience (MBA candidates); a debate with no number or stakes |
| 4 | financewithsharan `DgIEfOEM3l6` | 122K (0.47x) | 45 s | Interview: "if I were to invest in NCR real estate…" | 204 | 1.79 | 38% | Regional; a tip list; ends "there's no guarantee" |
| 5 | georgekamel `DgILH3ExSk6` | 15.7K (0.34x) | 53 s | Caller card "I only paid for 1 ticket on our vacation", with an audio waveform | 230 | 1.51 | 67% | Promising, but the **$3,000** comes at about 0:10 and the reel is mostly a static card + host reaction |
| 6 | andreijikh `ChtAVIZJ1od` | 51.5K (0.39x) | 35 s | "So this story starts with a billionaire…" | 195 | 1.41 | 78% | **Setup first**; the payoff number ($76M → $3.1B) arrives only in the last sentence |
| 7 | personalfinanceclub `Dehcp4lCM4Z` | 23.1K (0.41x) | 64 s | "When I get questions…", then a list of jargon (yield curve, M2 money supply…) | 189 | 1.41 | 93% | Abstract; no person, no number |
| 8 | humphreytalks `DgLWg8uym-q` | 36.6K (0.43x) | 74 s | "This is an ETF summary page" over a white web page | 220 | 1.22 | 52% (13.5 s still) | A tutorial; ends "follow my page and let me know" |
| 9 | scammerpayback `DecrKH7JiDk` | 93.7K (0.59x) | 48 s | Clip from another podcast starting mid-story: "they click on the ad…" | 278 | 3.30 | 98% | A scam topic, but a **reposted third-party clip**; no own stakes; the $550K loss only at the end |
| 10 | howmoneyworks `Dfm-XOiGJQy` | 180 (0.68x) | 24 s | "People often ask me what's the best part of my job" | 169 | 2.89 | 74% | About the creator, not the viewer's money |

### What separates top from bottom (with numbers)

1. **A specific money figure in the first sentence.**
   - In 6 of the 8 spoken top reels, a dollar figure or a price gap is heard or seen within ~5 s: $2.5M, −$100K plus screenshot, $600 vs $10,000, $65 more, $8B, $4.5M.
   - In the 8 spoken bottom reels, it happens in 0 within 5 s. The first figure comes at about 10 s in one reel (`DgILH3ExSk6`, $3,000) and only at the end in others (`ChtAVIZJ1od`, `DecrKH7JiDk`).
2. **A person with skin in the game, not a topic.**
   - Top openings are *I* + money: "I'm down $100K", "I bought $2.5M", "I go in the store…".
   - Bottom openings are about questions or the creator's job: "People often ask me…", "When I get questions…", "This is an ETF summary page…".
3. **A gap or a decision, not a list.**
   - Top reels pose one tension: is it a fake? when is it worth it? how is he a scumbag? which side?
   - Bottom reels are tip lists, tutorials, or a debate with no stakes.
4. **The payoff is held to the end, but the stakes are not.**
   - The ring reel tells you the gap ($600 vs $10,000) at 0:03 and holds the answer ($9,500 appraisal) for the last line.
   - The Ryan Cohen reel does the opposite: setup first, number last. It got 0.39x.
5. **Pace does not separate them; motion does a bit.**
   - Cuts per 10 s: median 1.35 (top) vs 1.46 (bottom).
   - Speaking rate: median 207 WPM (top) vs 212 WPM (bottom).
   - % of time moving: median ~89% (top) vs ~76% (bottom).
   - Both groups talk at ~205–215 WPM, far above our ~150–170. That is the niche norm, not a hit trait.
6. **Text-over-B-roll with a song flops unless it asks for a comment.**
   - All three 7–8 s music + text reels promising info elsewhere got 0.00–0.03x.
   - The one 7 s music + text reel that asked for an opinion got 3.6x and 741 comments.
7. **Endings that win are a rule or a send line.**
   - Humphrey ends on a screenshot-able two-color rule card.
   - Tori ends with "I'm just going to send them this", which tells viewers what to do with it.
   - Bottom endings are "follow my page and let me know" or nothing.
8. **Topical or cultural timing.**
   - A fraud movie that week (37x).
   - The market dropping that day (6.7x).
   - Christmas this-or-that (3.3x).
   - Costco week (3.1x).
   - Bottom reels are evergreen and generic.
9. **Choice and game formats work for face channels too.** georgekamel's "This or That" (3.3x) is the same mechanic as our best "two buttons" reel (1,253 views).

## 4. Ten rules for Bad Math

1. **Say a dollar figure in the first sentence, and show it on frame 0.** "He promised 1% a month for 17 years", not "This is the story of…". (Top: 6 of 8 within ~5 s. Bottom: 0 of 8.)
2. **Open on a gap of two numbers that should not both be true.** For example, the price vs the value ($600 vs $10,000), or the promise vs the math. The viewer stays to see which number wins. Give the stakes at 0:00 and the answer in the last line.
3. **Start in the middle of the scene, with a person.** "He walks into the bank with a cheque for…", not "So this story starts with…". Faceless is fine; personless is not. Every Decoded reel opens on the con artist or the victim doing something.
4. **One question per reel, answered with one equation built on screen.** Humphrey's $65 ÷ 2% = $3,250 card is exactly our product: build the equation piece by piece as it is spoken, then end on a two-color decision card. This is the format to copy most closely for What If.
5. **Make What If a game the viewer plays along with.** Two options on screen (red/green, left/right), the viewer commits, then the math reveals. Our best reel (two buttons) and georgekamel's This or That (3.3x) use the same mechanic. Consider a quick multi-round version: three choices in 45 s.
6. **Tie Decoded to what people are watching this week.** A new fraud documentary, a fresh conviction or sentencing, a viral scam in the news. The 37x reel is a 78 s fraud explainer pinned to a movie release. Keep a small "news peg" slot ready for each case in our library.
7. **End on a rule or a send line, not "follow for more".** For example, "If the return beats 12% a year with no bad months, it's a Ponzi until proven otherwise", or "Send this to the friend who…". Put the save/send reason in the script, not only in the caption.
8. **Ask for an easy opinion when the math has a debatable side.** "Would you take the $1M or the penny? Comment ONE or PENNY." Comment spikes in the sample come only from easy-to-answer prompts (741 comments on a "hot take" ask). Keep comment-a-word for reels with a real freebie or a real choice.
9. **Never post text-over-B-roll without a payoff on screen.** Reels that promise value "in the caption" or "in the doc" got 200–1,600 views even on a 2.2M account. Every Bad Math reel must deliver the number inside the video.
10. **Keep 45–90 s, but earn it with story, not with a faster cutter.** Length and cut rate did not separate hits from flops (60–90 s was the best bucket; cuts per 10 s 1.35 vs 1.46). What did: a stake in 3 s, one tension, a held payoff, plus visible change ~85–90% of the time. Talk at the niche's ~200 WPM, with no dead air. Faceless documentary stories (fern.tv: 26–42K views per part on 5.6K followers) show a fraud case can be told as a 2–3 part series that ends each part on "How did they do it?"

## 5. Files

- `niche/instagram.csv`: the 98-reel sample. Columns: id, url, creator, followers, views, likes, comments, duration, date, caption first line, format, style, views per follower, outlier, like and comment rates, CTA flags.
- `niche/instagram_excluded.csv`: pinned, off-topic and dropped-creator rows (with views).
- `niche/instagram/meta/`: yt-dlp JSON and duration for all 201 reels seen.
- `niche/instagram/<id>/`: video, audio, `transcript.json` for the 21 deep reads.
- `niche/instagram/pace/`: `open.png`, `sheet.png`, `stats.json` per deep read.
