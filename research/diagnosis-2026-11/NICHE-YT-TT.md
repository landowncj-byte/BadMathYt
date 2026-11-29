# Niche study: money-con and money-math Shorts on YouTube and TikTok (2026-11-29)

Question: what do successful videos in our niche (con stories decoded with numbers, money hypotheticals) do that ours don't?
Our baseline: 86 posts, median 45 impressions (YouTube) / 187 (TikTok), viewers watch 10–25 s of 65–90 s videos.

Study only. Nothing here is to be copied into our scripts or footage.

## Method

| | YouTube | TikTok |
|---|---|---|
| Sample | 105 Shorts ≤ 180 s → `niche/youtube.csv` | 100 videos ≤ 180 s → `niche/tiktok.csv` |
| How found | 61 `ytsearch` / "under 4 min" searches (ponzi, madoff, scam story, fyre, penny doubled, would you rather money, compound interest, lottery odds, billion visualized, …), plus the Shorts tabs of niche channels found that way. TV networks, news stations, trailers and gaming "money glitch" hits were dropped by hand. Then a spread across the view range, max 7 per channel. | Profile pages of 25 accounts (TikTok search does not work). Follower counts from the profile page. Only videos whose caption matches money/scam/what-if words. Spread across the view range, max 5–7 per account. |
| Fields | id, channel, subs, views, likes, comments, duration, upload date, title, format, `channel_median_views` (median of that channel's last 30–40 Shorts), `outlier_x` = views ÷ channel median | same + shares, saves, url |
| Deep read | top 10 and bottom 10 by views, picked to stay in niche (folders `niche/<platform>/<id>/`) | same |

Deep-read tooling: TikTok videos downloaded, `tools/pace.py` (cuts, % moving), Whisper small.en (full transcript, words per minute, first 15 s), opening sheets read by eye (`niche/tiktok/pace/<id>/open.png`).
**YouTube refused all video downloads** (HTTP 429, then "sign in to confirm you're not a bot"; no cookies allowed). Fallback, per video: the storyboard images (1 frame per 0.25–1 s, low-res) and YouTube's own auto-captions. So for YouTube, words per minute and first lines are exact, but "cuts/10 s" and "% changing" come from storyboard frames and are **not** comparable with the TikTok numbers or with our own pace.py numbers (0.25 s storyboards inflate the cut count). Opening montages: `niche/raw/yt_top_openings.png`, `niche/raw/yt_bottom_openings.png` (one row per video, one frame per second for the first 10 s).

Caveats: the YouTube sample comes from search, which favours hits and brand-new tiny uploads. The TikTok sample leans toward finance creators who show their face, because faceless scam and money-math accounts on TikTok could not be found without TikTok search. Views depend most on channel size (log-followers vs log-views correlation: 0.83 on YouTube, 0.43 on TikTok), so "top vs bottom" is partly "big vs small". To control for that I also used `outlier_x` (a video against its own channel's median).

## The data in numbers

| | YouTube | TikTok |
|---|---|---|
| Median views | 2,458 (quartiles 15 / 2,458 / 127k) | 11,450 (2.7k / 11.5k / 52.9k) |
| Median length | 59 s | 59 s |
| Length vs views (log–log correlation) | −0.08 (none) | +0.15 (slight) |
| Channels < 1k followers | 39 videos, **median 21 views** | 4 videos, median 1,345 |
| Channels 1k–100k | 23 videos, median 3,011 | 34 videos, median 2,881 |
| Channels 100k–10M | 34 videos, median 147,876 | 62 videos, median 25,050 |
| Videos at ≥ 3× own channel median: median length | 52 s (n=23) | 76 s (n=21) |
| Videos at ≤ 0.5× own channel median: median length | 51 s (n=25) | 53 s (n=31) |

Length buckets (YouTube, median views): 20–35 s **234k** (n=10) · 35–60 s 11k (n=38) · 60–90 s **389** (n=16) · 90–180 s 3k (n=35). On TikTok the 60–180 s buckets did best (24–30k), but almost all of those come from big face-on-camera accounts.

Topics, measured on YouTube:
- **"Penny doubled for 30 days"**: 9 videos. 4 small faceless channels got **0, 5, 9 and 136 views**. It only worked as a puzzle (zack d films "Ten Penny Puzzle", 4.5M views) or from channels that already had 100k+ followers. On TikTok, BigDataFactor's penny video got 421 views.
- **Famous con retold (Madoff, Ponzi, Eiffel Tower, Fyre, Theranos, FTX)**: 12 Shorts, **median about 5 views**, best 1,541. These are almost all faceless AI or cartoon narrations, and they are our "Decoded" format. One of them (`S6EkeLSPqs0`, Ponzi, "double their money in 45 days", 1920 Boston, ends "subscribe, next week the man who sold the Eiffel Tower") is nearly our own Ponzi short. It got **2 views**.
- **Money shown as a physical pile** ("this is $100 million", "spending $40 million in 30 s", "what a trillion looks like"): BigDataFactor, 103k subs, got **5.66M, 2.98M, 1.01M and 753k**, between 13× and 96× its own median. That is the best format-to-channel-size ratio in the whole set.
- **Scams exposed in the real world** (Mark Rober's carnival ladder game, 174M; a street magician exposing a fake "dancing toy", 13.7M, 3,800× the channel median; scam-baiting, 2.2M). There is a real object or person, live, and the trick is revealed on camera.

Title patterns (YouTube): titles with a number or $ had a lower median (136 vs 6,136). Titles with emoji (median 3), hashtags (68) and superlatives like "biggest" or "greatest" (5) were also low. That mostly says who uses them (tiny faceless channels), but it is the same signal from three angles: "The $65 BILLION Scam 💰 #shorts #berniemadoff" is the costume of a channel nobody watches. Top titles are plain and concrete: "Carnival Scam Exposed", "Spending $40 Million in 30 sec", "How To Solve The Ten Penny Puzzle". TikTok showed no title effect (median 9–24k with or without each feature).

## Deep read: top 10 and bottom 10 per platform

Views = total views; wpm = words per minute over the whole video; cuts/10 s and % moving: TikTok from pace.py, YouTube from storyboards (see caveat above).

| Group | Channel | Followers | Views | Len s | wpm | cuts/10s | % moving | Look | First spoken line |
|---|---|---|---|---|---|---|---|---|---|
| YT top | @MarkRober | 87800000 | 174116235 | 59 | 242 | 5.93 | 93.2 | face | "This carnival game is designed to take all your money, unless you know the scien..." |
| YT top | @RokasMagic | 377000 | 13708060 | 52 | 150 | 5.96 | 100.0 | face | "This person is scamming kids with fake dancing toys. I asked him how do they dan..." |
| YT top | @BigDataFactor | 103000 | 5655196 | 52 | 141 | 7.88 | 100.0 | faceless-real-3D | "So, check this out. This is $100 million fits neatly on just one pallet stacked ..." |
| YT top | @zackdfilms | 29900000 | 4552505 | 27 | 193 | 8.89 | 100.0 | faceless-hands | "Nine pennies lie flat inside this small square, but can you fit a tenth? If you ..." |
| YT top | @MagnatesMedia | 1860000 | 4116228 | 46 | 236 | 0.65 | 100.0 | clip(face) | "i mean when you really boil it down to the people who are watching just think ab..." |
| YT top | @LongBeachGriffy | 3630000 | 3559897 | 112 | 84 | 4.29 | 87.7 | face | "I am a millionaire yes yeah millionaire but I didn't come to talk about how I'm..." |
| YT top | @BigDataFactor | 103000 | 2976195 | 48 | 159 | 4.58 | 100.0 | faceless-real-3D | "this right here is a million dollar in $100 bills and this stack weighs about 10..." |
| YT top | @irlrosie | 1600000 | 2180306 | 115 | 109 | 40.35 | 99.8 | face+screen | "you have reached the Microsoft fraud detection Department by answering this call..." |
| YT top | @OneMinuteEconomics | 235000 | 848016 | 87 | 197 | 2.18 | 53.9 | faceless-cartoon | "let's assume a very generous Bank offers to pay John and Lisa a return of 10% pe..." |
| YT top | @KristoferYee | 741000 | 619775 | 52 | 183 | 2.5 | 98.1 | face | "Nvidia and AMD to significantly increase GPU prices starting next month describe..." |
| YT bottom | @AsimAnimates-24 | 4 | 0 | 170 | 142 | 17.06 | 99.4 | faceless-cartoon | "Would you take $1 million today? Or a single penny that doubles every day for a ..." |
| YT bottom | @VanishingBillions | 8 | 0 | 41 | 110 | 7.32 | 100.0 | faceless-AI | "By exploiting desperate emerging markets in India and South Africa, he utilized ..." |
| YT bottom | @TheImpossibleChoiceWYR | None | 0 | 55 | None | 0.18 | 32.1 | faceless-template | "(no captions)..." |
| YT bottom | @SilentWealthusa0 | 4 | 0 | 22 | 136 | 0.0 | 69.6 | faceless-text | "Poor people skip this. That's why they stay poor. You buy liabilities that drain..." |
| YT bottom | @ShortViralVideosWorldStories | None | 1 | 178 | 145 | 15.96 | 99.7 | faceless-cartoon | "In 1925, a man walked into a Paris hotel and sold the Eiffel Tower to a scrap de..." |
| YT bottom | @AnvilOfFocus | 1 | 2 | 100 | 112 | 21.7 | 97.3 | faceless-cartoon | "York, [music] 2008. One man stole $65 billion on paper. [music] Bernie Madoff, a..." |
| YT bottom | @mistershort-i7s | 1 | 2 | 59 | 142 | 27.8 | 99.6 | faceless-cartoon | "In 1920, a broke immigrant promised Boston he could double their money in 45 day..." |
| YT bottom | @VanishingBillions | 8 | 2 | 36 | 127 | 1.67 | 58.3 | faceless-AI | "In March 2022, state-sponsored cyber operatives pulled off the largest decentral..." |
| YT bottom | @Scamstory1 | None | 3 | 105 | 151 | 10.1 | 100.0 | faceless-AI-avatar | "hi I'm Bernie madof and I'll tell you my story I orchestrated one of the largest..." |
| YT bottom | @VanishingBillions | 8 | 0 | 70 | 84 | 6.71 | 95.8 | faceless-AI | "This data directly contradicts their official statement. &gt;&gt; The visual ass..." |
| TT top | @morningbrew | 1100000 | 3500000 | 121 | 208 | 2.64 | 34.4 | face | "Kevin O'Leary asks Utah an intriguing question. What if you give me 40,000 acres..." |
| TT top | @businessinsider | 560600 | 684900 | 163 | 164 | 1.84 | 89.0 | face | "Hi everybody, I'm Robert Burke, better known as the Naked Cowboy. I make roughly..." |
| TT top | @financefacts | 5772 | 585200 | 10 | 0 | 0.92 | 18.6 | faceless-photo | "..." |
| TT top | @morningbrew | 1100000 | 484400 | 80 | 172 | 3.75 | 97.2 | face | "Thank you for coming to my presentation about a messy codependent couple that va..." |
| TT top | @veritasium | 1800000 | 481800 | 99 | 196 | 3.82 | 76.8 | faceless-footage | "This isn't a threat, it's a stream of 50,000 molten tin droplets being shot out ..." |
| TT top | @erikakullberg | 8700000 | 368200 | 23 | 288 | 3.85 | 89.2 | face | "Hi, I'd like that bear for a dollar, please. That bear is $14. I can't just give..." |
| TT top | @austinhankwitz | 775500 | 293900 | 139 | 180 | 1.01 | 96.0 | face | "So something massive just happened in the finance space that's gonna unlock tax ..." |
| TT top | @humphreytalks | 3400000 | 293200 | 69 | 208 | 0.14 | 88.1 | face | "There's a kind of person who can afford to buy a home and chooses to rent anyway..." |
| TT top | @whatifshow | 2800000 | 682900 | 124 | 148 | 3.05 | 97.8 | face | "Here's what would happen if you drank liquid mercury. This shiny silver metal lo..." |
| TT top | @theinfographicsshow | 1700000 | 521700 | 31 | 195 | 2.55 | 84.0 | faceless-3D | "If you only drank coke, the high sugar and acid levels would erode your enamel a..." |
| TT bottom | @bigdatafactor | 251 | 224 | 37 | 167 | 0.26 | 100.0 | faceless-3D | "This right here is what 13 million dollars look like now Just imagine spending t..." |
| TT bottom | @bigdatafactor | 251 | 421 | 39 | 158 | 0.0 | 100.0 | faceless-3D | "Would you take 1 million dollars up front or a single penny that is doubled for ..." |
| TT bottom | @nicolelapin | 74400 | 269 | 45 | 153 | 1.53 | 73.6 | face | "The research shows that there's this glass cliff idea where women are brought in..." |
| TT bottom | @nicolelapin | 74400 | 292 | 53 | 142 | 1.11 | 74.4 | face | "I know you can't answer whether you would buy entropic on day one, but generally..." |
| TT bottom | @yahoofinance | 869500 | 846 | 83 | 190 | 0.36 | 86.8 | face | "There are many reasons why you want to keep a model internal. The main one being..." |
| TT bottom | @cnbcmakeit | 355100 | 862 | 84 | 181 | 2.02 | 58.3 | face | "About 11 percent of U.S. adults say they're currently taking a GLP-1 medication ..." |
| TT bottom | @economicsexplained | 15600 | 1139 | 33 | 168 | 0.3 | 61.1 | faceless-stock | "A universal basic income is a financial support system that gives money to every..." |
| TT bottom | @investopedia | 58300 | 1243 | 34 | 5 | 0.0 | 99.3 | faceless-text | "Thanks for watching!..." |
| TT bottom | @nolangouveia | 20500 | 1248 | 38 | 204 | 1.54 | 83.2 | face | "But what makes you more money? Picking stocks or choosing ETFs? What you need to..." |
| TT bottom | @thefinancialdiet | 42300 | 1057 | 97 | 217 | 1.02 | 84.7 | face | "Hi, I'm Chelsea Fagan, founder and CEO of The Financial Diet. And here are five ..." |

Group medians:

| | Views | Length | wpm | Face on camera |
|---|---|---|---|---|
| YouTube top 10 | 3.8M | 52 s | **171** | 5/10, plus 4 showing real objects or hands |
| YouTube bottom 10 | 0.5 | 64 s | **136** | 0/10: all AI-image, AI-avatar, cartoon or text templates |
| TikTok top 10 | 503k | 90 s | **188** | 7/10 |
| TikTok bottom 10 | 854 | 42 s | **168** | 6/10 |

### What the opening frames show

**YouTube top.** At frame 0 a real thing is already on screen and the voice points at it: a man in front of the ladder game; a man with a fake toy on a street; a pallet of $100 bills; nine pennies in a wooden square; a pile of cash on a table with "92 YEARS OF WORK". First lines use **"this" plus a claim or a challenge**:
- "This carnival game is designed to take all your money, unless you know the science behind the scam."
- "This person is scamming kids with fake dancing toys."
- "So, check this out. This is $100 million."
- "Nine pennies lie flat inside this small square, but can you fit a tenth?"

The stakes (your money, kids, $100M) and an open question arrive inside 3 s, and the picture is the proof.

**YouTube bottom.** 4 of 10 open on the same thing: a **dark navy cartoon night sky or city skyline** with nothing happening for 2–4 s (`k7uq`, `U5J`, `eCDb`, `S6Ek`). The others are AI stock-photo offices and glass towers, an AI "Bernie Madoff" avatar, a gold gradient with text, or a "WOULD YOU RATHER?!" title card. First lines open with **a date and a place**, in the voice of a history lecture:
- "In 1920, a broke immigrant promised Boston…"
- "New York, 2008. One man stole $65 billion…"
- "In 1925, a man walked into a Paris hotel…"
- "In March 2022, state-sponsored cyber operatives…"

Narration runs at 110–150 wpm, slow text-to-speech pacing. The script quality is often fine (the Ponzi one is tight). The packaging is what marks them.

**TikTok top.** A person or a striking real thing is in frame at 0 s, plus a caption that states the stakes:
- Kevin O'Leary "trade offer": "40,000 acres of untaxed land, twice the size of Manhattan".
- The Naked Cowboy in Times Square: "Breaking down my income…", with his "$83,56…" pay figure on screen.
- Veritasium: an arrow pointing at a thin line, "This isn't a thread. It's a stream of 50,000 molten tin droplets…" and then "the trillion-dollar tech industry".
- Erika Kullberg's skit, 288 wpm: "I'd like that bear for $1."
- What If: a person actually drinking from a cup, "Here's what would happen if you drank liquid mercury."
- The Infographics Show: a 3D man drinking a mountain of Coke bottles, then rotting teeth by second 4.
- financefacts (5.7k followers, 585k views, 100× its median): a 10 s still photo with one caption, "Ex-billionaire Raj Rajaratnam made over $50 million with insider trading", then "He was sentenced to 11 years in prison". No voice: one stake and one consequence.
- Humphrey Yang: a named recurring series card, "The Quiet Renter", with one word captioned at a time.

**TikTok bottom.**
- 4/10 are podcast or interview clips about abstract questions (Nicole Lapin twice, Yahoo Finance, a CNBC Make It explainer).
- 2/10 are text-only screens (Investopedia's "How much does cozy season cost?", a 19-line price list that doesn't move for 34 s).
- 2/10 are BigDataFactor: 3D cash piles, the **same format that has 5.6M views on its YouTube**, but on a 251-follower TikTok account (224 and 421 views). Same content, cold account: distribution is the account's, not only the video's.
- 1/10 is stock footage with a definition ("A universal basic income is a financial support system…").

The common thread is no concrete object and no personal stake in the first second.

### Structure and endings

- **Top videos use one object and one escalation, not a timeline.** "$100M on a pallet → buy 5 hypercars → still more than half left → 10 pallets = $1B." "Carnival ladder → center of mass dot → why you fall → it's the only all-skill game → bankrupt them by 83." The twist is a number that reframes the object, never a date.
- **Bottom con stories run chronologically.** Year → who he was → what he promised → it grew → he was caught → sentence → moral. The payoff (the math) arrives after 60–80% of the runtime, past the 10–25 s where our viewers leave.
- **Endings.** Top endings land a punchline or cut mid-thought so the video loops: Rober's "bankrupt by the time you're 83"; zack d films ends on the last coin sliding in; the irlrosie IVR ends on "are you still there?". Humphrey's call to action is a **share** ask aimed at a person ("if you know someone who rents on purpose, send this to them"). 4 of 10 YouTube bottoms end on "subscribe/follow for more" or a moral ("The lesson? Returns that never fall are the biggest lie of all").
- **Pace.** In both platforms the top group speaks faster (YouTube 171 vs 136 wpm, TikTok 188 vs 168). Motion did not separate the groups on YouTube: the AI-cartoon bottoms pan constantly (95–100% "changing"). Moving pixels are not the problem; nothing *meaningful* appears.

## What separates top from bottom

1. **A real, specific thing in frame 0 that the first sentence points at.** YouTube top: 9/10 have a real person, a physical object or real-looking money in the first frame (the tenth is a cartoon bank). Bottom: 0/10. They open on dark skies, AI stock, an AI avatar or a title card.
2. **The first line is a claim or challenge in the present tense, not a date.** 4/10 YouTube bottoms (all 4 of the con-history ones in cartoon style) open with a year or place. 0/10 tops do.
3. **Speaking pace.** 171–188 wpm in the tops vs 136–168 in the bottoms.
4. **The look of an "AI history narration" is itself a negative signal.** All 7 money/con-story videos in the YouTube bottom 10 used AI images, an AI avatar or the cartoon template. Our Decoded videos sit in that look and that topic list (the near-identical Ponzi short got 2 views).
5. **Topics everyone has done (penny doubled, Madoff, Ponzi, Eiffel Tower) only work with an established channel or a new physical angle** (a puzzle, a live exposé, a cash pile).
6. **Account history matters as much as format.** The same BigDataFactor videos: millions on YouTube, a few hundred on a cold TikTok.
7. **Length is not the lever for big accounts.** For small and faceless channels, YouTube hits cluster at 20–60 s (outlier median 52 s), and the 60–90 s YouTube bucket was the weakest (median 389). Our 65–90 s sits right in it.

## 10 rules for Bad Math

1. **Frame 0 = the money object, already on screen, real-looking**: a cash pallet, a fake oil tank, a lottery slip, a ladder game. No dark sky, logo, title card or empty establishing shot. If the first 2 s could be any video, cut them.
2. **First sentence: "This [object] [does something to your money]" + a test the viewer can take.** "This tank is full of salad oil. It isn't." is close; make it point at a visible thing and pose the question by second 3. Never start with "In 1963…" or "Boston, 1920." The year comes after the hook, as a twist ("…and it's 1920").
3. **Lead with the math, not the biography.** The number that reframes the object (10 pallets = $1B; 27,000 coupons vs millions needed) goes in the first 10 s, inside our real watch window, not at second 50.
4. **Speak at 175–190 wpm.** We measured 150–170 in our own cuts; the niche bottoms sit at about 136. No pauses between sentences.
5. **Drop the AI-documentary look for Decoded.** Every zero-view con short we found used AI stock offices, AI faces or cartoon night cities. Use real-looking 3D objects (BigDataFactor style), hands and props, or real archival photos with one bold caption (the financefacts style), and keep one object on screen for the whole story.
6. **Target 30–50 s on YouTube Shorts, 45–60 s on TikTok, until average watch passes 50%.** Our 65–90 s length sits in the weakest YouTube bucket (60–90 s, median 389 views). Cut to one object, one escalation, one twist.
7. **Retire the textbook versions of penny-doubled and famous-con retellings.** Measured: 0–136 views for small channels, median about 5 for con retellings. Keep the math, but change the frame: a puzzle ("can you fit a tenth?"), a live object, a modern case, or "you" as the victim ("this game is designed to take *your* money").
8. **End on a punchline number or cut mid-motion to loop.** No "follow for more", "subscribe" or moral line. If there is a call to action, make it a share ask aimed at a person ("send this to the friend who buys lottery tickets").
9. **Make one recurring, named series per lane with a fixed on-screen card** (Humphrey's "The Quiet Renter", BigDataFactor's "true scale" pile). Viewers and the algorithm learn the format. Stop rotating eight formats a week.
10. **Judge formats per platform, and give the account time.** A cold account can sink a proven format (BigDataFactor: 5.6M on YouTube vs 224 on TikTok). Stay in one lane for 3–4 weeks and compare against our own median, not against other channels. On TikTok, 7/10 top videos show a person; test a person-on-camera or skit version (a hand, a voice reacting, a role-play like "I'd like that bear for $1") against the faceless one.

## Files

- `niche/youtube.csv`, `niche/tiktok.csv`: the two samples (with `channel_median_views`, `outlier_x`, `fmt`).
- `niche/youtube/<id>/`: storyboard (`sb.mhtml`, `sb_sheet.png`, `sb_open.png`), auto-captions (`sb.en*.vtt`), `speech.json`.
- `niche/tiktok/<id>/`: `video.mp4` (git-ignored), `transcript.txt`, `speech.json`. Pace output: `niche/tiktok/pace/<id>/` (`open.png`, `sheet.png`, `stats.json`).
- `niche/raw/`: search and profile dumps, selection scripts (`pool_yt.py`, `pick_yt.py`, `pick_tt.py`, `build_csv.py`, `outlier.py`, `stats.py`), `transcribe.py`, `yt_fallback.py`, `deep.json`, and the opening montages `yt_top_openings.png` and `yt_bottom_openings.png`.
