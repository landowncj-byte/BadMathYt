# Tools review: graphify, rtk, ponytail

Date: 2026-11-29. Read-only review of shallow clones in `C:\Users\cjlan\repos\_review\`. Nothing was installed, built or run.

| Repo | Commit reviewed | Version in repo |
|---|---|---|
| graphify (safishamsi/graphify) | 5d962d2, 2026-11-28 | 0.9.123 |
| rtk (rtk-ai/rtk, branch `develop`) | 1c6fe07, 2026-11-29 | 0.49.0 in Cargo.toml, but GitHub's latest release is v1.2.1 (2026-11-19) |
| ponytail (DietrichGebert/ponytail) | ebd8654, 2026-11-22 | 5.3.3 |

Paths below are relative to each repo's root.

**Summary:** none of the three showed obfuscated code, base64 payloads, credential harvesting, or text that tells the agent to skip permission prompts. All three are acceptable, with the settings listed in each verdict.

---

## 1. graphify (`pip install graphifyy`, `graphify install`, `/graphify .`)

**What it does.** It scans a folder (code, docs, images, video) and builds a local knowledge graph: a report, an HTML view, and query commands, so the agent can find things without grepping everything. Code is parsed locally. Docs and images are read by Claude subagents in your own session.

**Fit for BadMathYt: low to moderate.** The repo is mostly markdown plans, a small `tools/` folder of Node scripts, and big `videos/` folders. A graph is most useful on a large codebase. Here it adds tokens and a `graphify-out/` folder for little gain. If you try it, point it at `tools/` and not at `.`.

**Package identity: OK, low typosquat risk.**
- `pyproject.toml:6` is `name = "graphifyy"`, and `:57-60` points to `github.com/Graphify-Labs/graphify`.
- The PyPI JSON for `graphifyy` lists the same project URLs. Its latest version is 0.9.123, the same as the clone.
- `README.md:220` says the official package is `graphifyy` (double y) and that other `graphify*` packages are not affiliated.
- The clone's remote is safishamsi/graphify and its commits are by safishamsi. The org repo's sponsor link is safishamsi, so this looks like a transfer or mirror.
- Typing `graphify` (one y) on pip installs some other package. Type `graphifyy` exactly.

**What `graphify install` changes** (on Windows the platform defaults to `windows`, `graphify/install.py:2798`):
- It copies a skill to `~/.claude/skills/graphify/SKILL.md` (from `graphify/skill-windows.md`; `_PLATFORM_CONFIG["windows"]` at `install.py:852-857`).
- It appends a short `# graphify` block to the global `~/.claude/CLAUDE.md` (`install.py:1110-1118`, text at `:689-697`). Every Claude Code session in every project will see it.
- It adds no hooks, no settings.json changes, no permissions and no PATH or profile edits. Hooks only come from the separate `graphify claude install`. That command adds PreToolUse hooks on Bash|Grep and Read|Glob that inject "use the graph" hints (`install.py:570-605`, help text `__main__.py:1043`). Don't run it.
- The `/graphify` skill installs `graphifyy` with pip or `uv tool` if it can't find it (`skill-windows.md:114-121`). It writes `graphify-out/` into the target folder.
- Removal: `graphify uninstall`.

**Network.**
- There is no telemetry. The query log is opt-in and local (`graphify/querylog.py:15-30`). The CLI prints Graphify Cloud signup links (`install.py:1139-1140`), and the skill tells the agent to suggest Graphify Cloud once (`skill-windows.md:835-844`). Those are ads, not uploads.
- File contents can go to a cloud LLM in two cases:
  - **Skill flow.** If `GEMINI_API_KEY` or `GOOGLE_API_KEY` is set, docs are sent to Google (generativelanguage.googleapis.com) instead of Claude subagents (`skill-windows.md:200-206`).
  - **Headless `graphify extract`.** It auto-picks any cloud provider whose key is in the environment: Gemini, Kimi, Anthropic, OpenAI, DeepSeek, Azure or Bedrock (`graphify/llm.py:3682-3689`, `graphify/cli.py:5121-5130`).
  - Turn this off with `GRAPHIFY_BACKEND=none` (`llm.py:3626`, `cli.py:5106`).
- Video: if `faster-whisper` is installed, the skill transcribes every video it finds (`skills/windows/references/transcribe.md`; `graphify/transcribe.py:23-50`). Whisper downloads a model on first use. That is slow on `videos/`.
- Viewer HTML files load d3 and mermaid from CDNs (`tree_html.py:398`, `callflow_html.py:1716`).

**Arbitrary code.** The PyPI install itself is normal; I found no postinstall step. The skill can run `pip install graphifyy` on its own (`skill-windows.md:116-120`). It never pipes curl into a shell.

**Red flags.** None found. The skill's `description` is broad ("use for any question about a codebase", `skill-windows.md:3`), so it may trigger often.

**Verdict: optional. Install only with these settings, or skip.**
- Set `GRAPHIFY_BACKEND=none`.
- Don't set a Gemini key.
- Don't run `graphify claude install`.
- Run `/graphify tools` (or add a `.graphifyignore` that excludes `videos/`, `archive/` and `node_modules/`), not `/graphify .`.
- It's fine to skip. The project is small enough that plain search works.

---

## 2. Rust Token Killer, rtk (release binary, `rtk init -g`, `rtk gain`)

**What it does.** A PreToolUse hook rewrites the agent's shell commands (`git status` becomes `rtk git status`), and rtk prints a shorter version of the output. That saves context tokens. `rtk gain` shows how much it saved.

**Fit for BadMathYt: moderate.**
- It helps with noisy `git`, `npm` and test output, and it has a Playwright filter (`src/cmds/js/playwright_cmd.rs`).
- It has no ffmpeg filter, so ffmpeg output passes through unchanged.
- The hook matches only Claude Code's **Bash** tool (`src/hooks/constants.rs:16`). Commands Claude runs through the **PowerShell** tool on this PC are not rewritten, so the savings will be smaller here.

**Windows.**
- There is an official `rtk-x86_64-pc-windows-msvc.zip` (`.github/workflows/release.yml:59`; `docs/guide/getting-started/installation.md:62-70`). The README also documents `winget install rtk-ai.rtk` (`README.md:77-81`).
- The hook is a native `rtk hook claude` command and needs no bash or jq (`installation.md:88`; `docs/guide/getting-started/supported-agents.md:335`). That works with Git Bash.
- Releases publish a `checksums.txt` (`release.yml:283-286`). Check the zip against it.
- The `develop` branch I reviewed is not the exact tagged release source.
- Don't use `cargo install rtk`; that is a different crate (`INSTALL.md:70`).

**What `rtk init -g` changes** (`src/hooks/init/claude.rs:640-760`):
- It writes `~/.claude/RTK.md`, an 8-line note (`hooks/rtk-awareness.md`), and adds `@RTK.md` to the global `~/.claude/CLAUDE.md` (`claude.rs:666-673`).
- It adds a PreToolUse hook, matcher `Bash`, command `rtk hook claude`, to `~/.claude/settings.json`. It asks first ("Patch existing …?", `src/hooks/init/mod.rs:1339-1341`) and keeps a backup.
- It writes a filters template to `~/.config/rtk/filters.toml` (`claude.rs:740`).
- It may then ask two more questions. Answer **N** to both:
  - **Proxy.** This would set `env.ANTHROPIC_BASE_URL` in settings.json so all Claude API traffic goes through a local daemon. It is only offered if a separate `rtk-proxy` binary is installed (`mod.rs:1061-1104`), and it disables Remote Control.
  - **Delegation.** This would send oversized reads to Gemini 2.5 Flash using your `GEMINI_API_KEY` (`mod.rs:1287-1316`).
- No PATH or shell profile edits. You put `rtk.exe` on PATH yourself.
- **Permissions.** The hook says "allow" only when the original command already matches one of your own allow rules. Otherwise Claude Code's normal prompt still appears (`src/hooks/hook_cmd.rs:296-325`, `src/hooks/permissions.rs:20-45`). It does not widen permissions.

**Can it hide errors?**
- By design, exit codes pass through unchanged, and if a filter fails you get the raw output (`README.md:149`).
- Test output keeps the failures and collapses the passes (`README.md:138`).
- Full raw output is saved locally and can be fetched with `rtk recall <hash>` (`src/core/tee.rs:17-26`; the default store is SQLite, `src/core/retriever.rs:56`). `RTK.md` tells Claude to re-run with `rtk bypass <cmd>` when output looks wrong.
- Remaining risk: summarized output can drop a warning that matters, such as a warning line in a render log. When debugging, run `rtk bypass ...` or add the command to `exclude_commands` in the config (`src/core/config.rs:123`).
- Note that raw command output, which can include secrets that get printed, is stored locally.

**Network.**
- Telemetry is off unless you say yes. `rtk init` asks "Enable anonymous telemetry? [y/N]" (`mod.rs:1354-1390`), and nothing is sent without consent (`src/core/telemetry.rs:34-60`).
- If enabled, it sends one ping a day to a host baked in at build time; the host isn't named in the source (`telemetry.rs:17-18`, `docs/TELEMETRY.md:162`). The ping holds command names (not arguments), savings counts, OS, version and a random device hash (`telemetry.rs:148-185`).
- Force it off with `RTK_TELEMETRY_DISABLED=1` (`src/core/telemetry_cmd.rs:6-7`) or `rtk telemetry disable`.
- No auto-update or update check found. No upload of code or output unless you configure the LLM delegation or proxy features.

**Arbitrary code.** Only the optional `curl … install.sh | sh` route (`INSTALL.md:44-47`), which you are not using. The release zip is a plain binary.

**Red flags.** None. `RTK.md` tells the agent to "treat [condensed output] as the complete result". That fits the tool's stated purpose, but keep it in mind when debugging.

**Verdict: install with these settings.**
- Verify the zip's SHA-256 against `checksums.txt`.
- During `rtk init -g`, answer **y** to the settings.json patch and **N** to telemetry, proxy and delegation.
- Set `RTK_TELEMETRY_DISABLED=1` as a user environment variable.
- Expect smaller savings because PowerShell-tool calls aren't rewritten.
- Undo with `rtk init -g --uninstall`.

---

## 3. ponytail (`/plugin marketplace add DietrichGebert/ponytail`, `/plugin install ponytail@ponytail`)

**What it does.** A prompt-only "lazy senior dev" style. At every session start it injects rules telling Claude to make the smallest complete change, reuse existing code, and add no unrequested features. It also adds `/ponytail-review`, `/ponytail-audit` and related commands.

**Fit for BadMathYt: moderate.** It pushes against over-built scripts, which suits a small Node toolset. It also tells the agent never to cut validation, security or anything the user asked for (`skills/ponytail/SKILL.md:42`). It is about code style only and does nothing for rendering or posting.

**What install changes.**
- The plugin registers three hooks, all `node -e require(.../hooks/*.js)` (`.claude-plugin/plugin.json:9-11`; `hooks/claude-codex-hooks.json:3,16,28`):
  - **SessionStart** injects the rules (`skills/ponytail/SKILL.md`) plus a map of up to 2,000 characters of your project's function names, built from `git ls-files` (`hooks/ponytail-activate.js:55-75`, `hooks/ponytail-map.js:42`).
  - **SubagentStart** injects the rules into subagents.
  - **UserPromptSubmit** watches for `/ponytail …` and "stop ponytail".
- None of these hooks intercept or rewrite tool calls. Node must be on PATH.
- It writes small flag files in `~/.claude` (`.ponytail-active`, `.ponytail-statusline-nudged`) and copies `ponytail-statusline.ps1` into `~/.claude` (`ponytail-activate.js:100-135`).
- Once, it tells Claude to "proactively offer" to add a statusLine to settings.json that runs `powershell -ExecutionPolicy Bypass -File "~/.claude/ponytail-statusline.ps1"` (`ponytail-activate.js:136-150`). This is an offer, not an automatic edit. Decline it unless you want the badge.
- A Claude Code mod (`hooks/claude-band.json`, `hooks/band/register.tsx:154-170`) writes a per-project CSV after every turn (cost, tokens, turns, task name) to `~/.config/ponytail/band/` and rebuilds a `board.html` there. This is on by default (`plugin.json:15-19`, `ledger: true`).
- No PATH changes and no permissions granted. Remove with `/plugin uninstall ponytail@ponytail`.

**Network.**
- There is no telemetry. The only outbound call is an optional webhook: blank by default, https only, and it sends the per-turn CSV row with task names unless you turn that off (`plugin.json:21-37`, `hooks/band/register.tsx:166-180`, `hooks/band/metrics.ts:307`). Leave it blank.
- `/ponytail band import` reads your past Claude Code transcripts locally to compute costs (`hooks/ponytail-band-import.js:1-4`, started at `hooks/ponytail-mode-tracker.js:86`).

**Arbitrary code.** The code in the plugin's hooks runs at every session start, and marketplace plugins update from the GitHub repo. A future commit would run without a new review. Turn off auto-update for this marketplace in `/plugin`, or re-review before updating.

**Red flags.** None found. I searched for "ignore previous", "without asking", `bypassPermissions`, `eval`/`atob` and similar: no hits in hooks or skills. The injected text sticks to the stated purpose.

**Verdict: install with these settings.**
- Leave the webhook empty.
- Turn `ledger` off if you don't want per-turn cost CSVs.
- Decline the statusline offer.
- Turn off marketplace auto-update.
- If its "smallest change" bias ever fights the project's RULES.md, say "stop ponytail" or set `defaultMode` to `lite`.

---

## Bottom line
- **rtk:** install with the settings above. It has the most value, and its telemetry is off by default.
- **ponytail:** install with the settings above. It is low risk and only changes the prompt.
- **graphify:** optional, and the project is small enough that skipping it is reasonable. If you use it, set `GRAPHIFY_BACKEND=none` and graph only `tools/`.
