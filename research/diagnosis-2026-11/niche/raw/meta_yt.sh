cd "$(dirname "$0")"; Y=../../../../.venv/Scripts/yt-dlp
cat yt_ids.txt | tr -d '\r' | xargs -P 6 -I{} sh -c "[ -s yt_meta/{}.json ] || timeout 90 $Y -j --skip-download 'https://www.youtube.com/shorts/{}' > yt_meta/{}.json 2>/dev/null"
echo done
