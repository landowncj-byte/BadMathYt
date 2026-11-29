# Bad Math local setup (Windows). Run in PowerShell from the repo folder:  .\setup.ps1
# Safe to run more than once. Read LOCAL-SETUP.md first.
$ErrorActionPreference = "Stop"
function Have($c) { [bool](Get-Command $c -ErrorAction SilentlyContinue) }

Write-Host "== 1/5 System tools (winget) =="
if (-not (Have git))    { winget install -e --id Git.Git --accept-source-agreements --accept-package-agreements }
if (-not (Have node))   { winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements }
if (-not (Have ffmpeg)) { winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements }
if (-not (Have python)) { winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements }
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
foreach ($c in "git","node","ffmpeg","python") { if (-not (Have $c)) { Write-Host "$c is not on PATH yet. Close this window, open a new PowerShell, and run setup.ps1 again."; exit 1 } }

Write-Host "== 2/5 Render engine (Playwright 1.63 + Chromium) =="
if (-not (Test-Path package.json)) { npm init -y | Out-Null }
npm install playwright@1.63.0
npx playwright install chromium

Write-Host "== 3/5 Python environment (.venv) =="
if (-not (Test-Path .venv)) { python -m venv .venv }
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install numpy soundfile faster-whisper pillow yt-dlp

Write-Host "== 4/5 Folders =="
New-Item -ItemType Directory -Force inbox | Out-Null

Write-Host "== 5/5 Checks =="
node -e "console.log('playwright', require('playwright/package.json').version)"
ffmpeg -version | Select-Object -First 1
.\.venv\Scripts\python -c "import faster_whisper, soundfile, numpy, PIL; print('python packages ok')"
node brand/engine-v2/bm2.cjs check brand/engine-v2/demo-characters
Write-Host ""
Write-Host "Done. Next: open Claude Code in this folder and paste the prompt from RESUME.md."
