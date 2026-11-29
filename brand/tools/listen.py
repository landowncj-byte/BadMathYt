"""Listen to a video for Claude: words, levels, pacing and a spectrogram, as a text report + one picture.

usage: .venv/Scripts/python brand/tools/listen.py <video.mp4> [--script script.txt] [--out <dir>]
Writes <out>/listen.txt and <out>/spectrogram.png (default out: next to the video, listen/).
Checks: script vs what is actually heard (missing / wrong words), loudness (-14 LUFS target, peaks <= -1 dBTP),
music under the voice in the gaps between words (RULES 116: >= 10 dB), dead air > 1 s, words per minute.
"""
import difflib, json, os, re, subprocess, sys
import numpy as np, soundfile as sf


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="replace")


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def words_of(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("-", " "))


def main():
    a = sys.argv[1:]
    video = a[0]
    script = open(a[a.index("--script") + 1], encoding="utf8").read() if "--script" in a else None
    out = a[a.index("--out") + 1] if "--out" in a else os.path.join(os.path.dirname(os.path.abspath(video)), "listen")
    os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, "audio16k.wav")
    sh(["ffmpeg", "-v", "error", "-y", "-i", video, "-ac", "1", "-ar", "16000", wav])
    y, sr = sf.read(wav, dtype="float32")
    dur = len(y) / sr
    rep = []

    # loudness + peaks (ffmpeg's EBU R128 meter)
    lo = sh(["ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", lo)
    P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lo)
    lufs, peak = (float(I[-1]) if I else None), (float(P[-1]) if P else None)
    rep.append(f"LOUDNESS  {lufs} LUFS (target -14)   true peak {peak} dBTP (max -1)"
               + ("   <- TOO QUIET/LOUD" if lufs is None or abs(lufs + 14) > 1.5 else "")
               + ("   <- CLIPPING RISK" if peak is not None and peak > -1 else ""))

    # words heard (faster-whisper, word times)
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    ws = [w for s in m.transcribe(y, language="en", word_timestamps=True)[0] for w in s.words]
    heard = " ".join(w.word.strip() for w in ws)
    span = (ws[-1].end - ws[0].start) if ws else 1
    n = len(words_of(script)) if script else len(ws)     # Whisper writes "one ninety-nine" as one word: count the script
    rep.append(f"PACE      {n} words in {span:.1f} s = {n / span * 60:.0f} wpm (findings target 190-210)")

    # music under the voice: RMS inside words vs in the gaps between them
    inside = np.zeros(len(y), bool)
    for w in ws:
        inside[int(w.start * sr):int(w.end * sr)] = True
    frame = sr // 20                                     # 50 ms windows
    rms_in, rms_gap = [], []
    for i in range(0, len(y) - frame, frame):
        r = np.sqrt(np.mean(y[i:i + frame] ** 2))
        (rms_in if inside[i:i + frame].mean() > 0.8 else rms_gap if inside[i:i + frame].mean() == 0 else []).append(r)
    if rms_in and rms_gap:
        v, g = db(np.median(rms_in)), db(np.median(rms_gap))
        rep.append(f"BALANCE   voice {v:.1f} dB, gaps (music+sfx) {g:.1f} dB -> music {v - g:.1f} dB under the voice"
                   + ("   <- MUSIC TOO LOUD (RULES 116: >= 10 dB)" if v - g < 10 else ""))

    # dead air: gaps between words over 1 s (start and end excluded)
    gaps = [(ws[i].end, ws[i + 1].start) for i in range(len(ws) - 1) if ws[i + 1].start - ws[i].end > 1.0]
    rep.append("DEAD AIR  " + (", ".join(f"{a:.1f}-{b:.1f}s" for a, b in gaps) if gaps else "none over 1 s"))

    # script vs heard: which script words never came through
    if script:
        sw, hw = words_of(script), words_of(heard)
        sm = difflib.SequenceMatcher(a=sw, b=hw, autojunk=False)
        issues = [(op, " ".join(sw[i1:i2]), " ".join(hw[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
        rep.append(f"WORDS     {sm.ratio() * 100:.0f}% of the script heard as written ({len(issues)} differences; "
                   "number formatting like '199' vs 'one ninety nine' also shows here)")
        for op, s, h in issues[:25]:
            rep.append(f"          {op:8s} script: {s!r:40s} heard: {h!r}")
    rep.append("HEARD     " + heard)

    # spectrogram picture (log frequency; voice band = 100-4000 Hz)
    png = os.path.join(out, "spectrogram.png")
    sh(["ffmpeg", "-v", "error", "-y", "-i", video, "-lavfi",
        "showspectrumpic=s=1600x500:legend=1:fscale=log:color=intensity", png])
    rep.append(f"PICTURE   {png}  ({dur:.1f} s)")
    open(os.path.join(out, "listen.txt"), "w", encoding="utf8").write("\n".join(rep) + "\n")
    os.remove(wav)
    print("\n".join(rep))


if __name__ == "__main__":
    main()
