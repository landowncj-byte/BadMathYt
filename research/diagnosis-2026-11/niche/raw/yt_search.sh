#!/usr/bin/env bash
# YouTube search sweep (flat) -> raw/yt_search/<n>.json
cd "$(dirname "$0")"; mkdir -p yt_search; Y=../../../../.venv/Scripts/yt-dlp
i=0
while IFS= read -r q; do i=$((i+1)); [ -z "$q" ] && continue
  timeout 120 $Y --flat-playlist -J "ytsearch30:$q" > yt_search/$i.json 2>/dev/null && echo "$i ok $q"
done <<'Q'
ponzi scheme explained shorts
bernie madoff shorts
scam explained shorts
fraud story shorts
con man story shorts
theranos elizabeth holmes shorts
fyre festival scam shorts
fake prince scam shorts
biggest scams in history shorts
how scammers trick you math shorts
money what if shorts
would you rather money shorts
penny doubled for 30 days
1 million dollars or penny doubled
compound interest explained shorts
lottery math shorts
lottery winner odds shorts
your weight in money would you rather
how much is a billion dollars shorts
casino math house edge shorts
pyramid scheme math shorts
financial fraud documentary short
white collar crime story shorts
crypto scam explained shorts
what if you invested 1000 shorts
money math trick shorts
Q
