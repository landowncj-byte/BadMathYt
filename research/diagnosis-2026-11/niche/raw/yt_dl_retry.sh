cd "$(dirname "$0")/.."
for round in 1 2 3 4 5 6 7 8; do
  miss=0
  for id in $(grep '^youtube' raw/deep_ids.txt | cut -d' ' -f3- | tr -d '\r'); do
    ls youtube/$id/video.* >/dev/null 2>&1 && continue
    timeout 180 ../../../.venv/Scripts/yt-dlp -q --no-playlist --js-runtimes node -f "b[ext=mp4]/b" -o "youtube/$id/video.%(ext)s" "https://www.youtube.com/shorts/$id" 2>youtube/$id/dl.err
    ls youtube/$id/video.* >/dev/null 2>&1 && echo "r$round ok $id" || { echo "r$round fail $id"; miss=$((miss+1)); }
    sleep 15
  done
  [ $miss = 0 ] && break
  sleep 300
done
echo FINISHED
