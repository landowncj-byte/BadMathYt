# Running Bad Math on the Windows PC (RTX 5070)

From 2026-11-29 the whole workflow runs on the owner's PC. The cloud session only keeps the comment sweep. Everything needed is in this repo.

## 1. Get the project
In PowerShell, in the folder where the project should live:
```
git clone https://github.com/landowncj-byte/BadMathYt.git "Bad Math"
cd "Bad Math"
```
If the folder already exists, run `git pull` inside it instead.

## 2. Install the tools
```
Set-ExecutionPolicy -Scope Process Bypass
.\setup.ps1
```
The script installs Git, Node, ffmpeg and Python through winget, then Playwright 1.63 with Chromium, and a Python environment in `.venv` (numpy, soundfile, faster-whisper, pillow, yt-dlp). If it says a tool is "not on PATH yet", open a new PowerShell window and run it again.

## 3. Connect the accounts in Claude Code
Posting and voice use two connectors. Add both in Claude Code on the PC (Settings → Connectors) and sign in:
- **PostFast** (`mcp.postfa.st`): posting, analytics, comments.
- **ElevenLabs**: the Owen voice.

Account ids used in posts:
| Platform | Id |
|---|---|
| YouTube (BadMath) | `7615365c-4085-4841-ae0b-7af4c8c441de` |
| TikTok | `095075de-53fe-407f-9d08-4b5f47ed8390` |
| Instagram (badmath.tv, REEL) | `1beb5c7d-4c01-4abf-a91f-0880aa3dee7e` |
| Facebook (BadMath.tv, REEL) | `d999359b-223e-4dfc-a6a1-bf0e120086e5` |

Owen voice: voice_id `83MXTnoLsr3jX4Sl4gL4`, model eleven_v4, one take per cut.

## 4. What is different from the cloud
| Cloud | PC |
|---|---|
| `/root/tts/.venv/bin/python brand/voice/voice_owen.py <cut> <take.mp3>` | `.\.venv\Scripts\python brand\voice\voice_owen.py <cut> <take.mp3>` |
| `python3 ...` | `.\.venv\Scripts\python ...` |
| CPU render | GPU render: set `$env:BM2_GPU = "1"` before `node brand/engine-v2/bm2.cjs render ...` |
| TikTok blocked, Instagram behind a login wall | Both reachable (yt-dlp, or the logged-in browser) |
| Files under `/home/user/badmathyt` | The cloned folder |

Notes:
- The first GPU render should be a 30-frame test compared against a CPU frame, to confirm the picture matches.
- Intermediate render files (`build/video_noaudio.mp4`, `build/parts`) are not in git. A video that needs a new mix on the PC has to be rendered there first.
- Kokoro (the old backup voice) is not installed by the script. It is only a fallback if ElevenLabs credits run out.
- Videos over 100 MB cannot be pushed to GitHub.

## 5. Skills and tools
- **Video skills plugin:** `tools/video-gen-skills-plugin.zip` is the plugin used in the cloud (reverse-any-video, breakdown, hook-writer and the rest). Install it in Claude Code on the PC from that file.
- **The owner asked for three more tools.** They could not be downloaded or read from the cloud session, so look over each project before installing it:
  - **graphify** (github.com/safishamsi/graphify): `pip install graphifyy`, then `graphify install`. Inside Claude Code: `/graphify .`
  - **Rust Token Killer** (github.com/rtk-ai/rtk): download the release binary, then `rtk init -g`. Check with `rtk gain`. Do not use `cargo install rtk`; that is a different project with the same name. Windows support is unconfirmed.
  - **ponytail** (github.com/DietrichGebert/ponytail): in Claude Code, `/plugin marketplace add DietrichGebert/ponytail`, then `/plugin install ponytail@ponytail`, then start a new session.

## 6. Big files from the owner
Put them in `inbox/` inside the project folder (for example the Town Story Engine zip). The local session reads them from disk; nothing needs uploading. `inbox/` contents are not committed.

## 7. Start working
Open Claude Code in the project folder and paste the prompt in `RESUME.md`.
