---
description: 'GitHub CLI and Windows utilities for a solo dev: ripgrep, fd, fzf, zoxide, lazygit, delta, mise, uv, hyperfine, ShareX, Tracy and Perfetto profilers, gitleaks, trivy, Bevy and Rust helpers, yt-dlp/ffmpeg builds, with license and freshness. Read when setting up a machine, a profiling pass or a secret-leak check.'
tags: [toolbox, tools, git, profiling, windows, rust]
updated: 2026-12-03
---
# Toolbox: dev utilities

Stars and last push from the GitHub API on 2026-12-03. Many are one `winget` or `scoop` install; verify the package source before installing.

## How-to / examples

### Search, shell, git

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) | Very fast text search | Unlicense | 70712 / 2026-11-24 | Searching a big repo |
| [sharkdp/fd](https://github.com/sharkdp/fd) | Fast file finder | Apache-2.0 | 45383 / 2026-12-03 | Finding files without find |
| [junegunn/fzf](https://github.com/junegunn/fzf) | Fuzzy finder for history and files | MIT | 84766 / 2026-12-01 | Terminal recall |
| [ajeetdsouza/zoxide](https://github.com/ajeetdsouza/zoxide) | Smart `cd` | MIT | 40979 / 2026-12-03 | Jumping between project folders |
| [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit) | Terminal git UI | MIT | 84274 / 2026-12-03 | Staging hunks, fixing history |
| [dandavison/delta](https://github.com/dandavison/delta) | Readable git diffs | MIT | 33031 / 2026-12-03 | Reviewing diffs in terminal |
| [jdx/mise](https://github.com/jdx/mise) | One tool to pin Node, Python, Rust, Java versions per project | MIT | 36763 / 2026-12-03 | Different projects need different runtimes |
| [astral-sh/uv](https://github.com/astral-sh/uv) | Very fast Python installer and venv | Apache-2.0 | 92943 / 2026-12-03 | Python scripts and clip-processing pipelines |
| [microsoft/terminal](https://github.com/microsoft/terminal) | Windows Terminal | MIT | 105588 / 2026-12-03 | Default shell host |
| [microsoft/winget-cli](https://github.com/microsoft/winget-cli) | Windows package manager | MIT | 26671 / 2026-12-03 | Reproducible machine setup |
| [ScoopInstaller/Scoop](https://github.com/ScoopInstaller/Scoop) | User-level package manager, no admin | custom (not checked) | 24855 / 2026-12-02 | Installs that should not need elevation |

### Measure and profile

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [sharkdp/hyperfine](https://github.com/sharkdp/hyperfine) | Command benchmarking with stats | Apache-2.0 | 29453 / 2026-11-01 | Comparing startup times of builds |
| [wolfpld/tracy](https://github.com/wolfpld/tracy) | Frame profiler for C++, Rust and others | custom (BSD-style, not checked) | 17223 / 2026-12-03 | Frame spikes in a game or plugin UI |
| [google/perfetto](https://github.com/google/perfetto) | Trace viewer | Apache-2.0 | 6889 / 2026-12-03 | Timeline traces (also used by melatonin_perfetto) |
| [microsoft/perfview](https://github.com/microsoft/perfview) | .NET CPU, GC and startup traces | MIT | 4791 / 2026-12-02 | WPF app startup or GC pauses |
| [ocornut/imgui](https://github.com/ocornut/imgui) | Immediate-mode debug UI | MIT | 77351 / 2026-12-03 | In-game debug panels (Bevy, C++) |
| [WerWolv/ImHex](https://github.com/WerWolv/ImHex) | Hex editor with patterns | GPL-2.0 | 56170 / 2026-12-03 | Looking at save and asset file formats |

### Capture, media, automation

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [ShareX/ShareX](https://github.com/ShareX/ShareX) | Screenshots, region GIFs, upload to files | GPL-3.0 | 41642 / 2026-12-01 | Fast screenshots for feedback loops |
| [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | Recording | GPL-2.0 | 80470 / 2026-12-03 | Clips and showcase video |
| [BtbN/FFmpeg-Builds](https://github.com/FFmpeg-Builds/FFmpeg-Builds) | Windows ffmpeg builds (repo shows as FFmpeg-Builds/FFmpeg-Builds) | MIT | 12094 / 2026-12-03 | Getting ffmpeg without a random site |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Media downloader | Unlicense | 212626 / 2026-12-02 | Only for content you own or may reuse |
| [AutoHotkey/AutoHotkey](https://github.com/AutoHotkey/AutoHotkey) | Windows scripting and hotkeys | GPL-2.0 | 13591 / 2026-11-29 | Quick macros |
| [Flow-Launcher/Flow.Launcher](https://github.com/Flow-Launcher/Flow.Launcher) | Keyboard launcher | MIT | 16158 / 2026-12-03 | Faster app and file open |
| [microsoft/PowerToys](https://github.com/microsoft/PowerToys) | Window zones, rename, color picker | MIT | 141747 / 2026-12-03 | Daily Windows quality of life |
| [LGUG2Z/komorebi](https://github.com/LGUG2Z/komorebi) | Tiling windows | custom (source-available, not checked) | 15445 / 2026-11-29 | Optional |

### Security checks before pushing

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) | Find keys and tokens in code and history | MIT | 31525 / 2026-11-25 | Before a repo goes public (bot tokens, API keys) |
| [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog) | Secret scanner that verifies keys | AGPL-3.0 | 29862 / 2026-12-03 | Deeper scan; AGPL matters only if embedded |
| [google/osv-scanner](https://github.com/google/osv-scanner) | Dependency vulnerability scan | Apache-2.0 | 11698 / 2026-12-03 | Before shipping an Electron or Node app |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Dependency and config scanner | Apache-2.0 | 40001 / 2026-12-03 | Same, wider scope |

### Rust and Bevy

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [bevyengine/bevy](https://github.com/bevyengine/bevy) | The engine | Apache-2.0 | 50184 / 2026-12-03 | Always pin the exact version; releases break APIs |
| [bevy-cheatbook/bevy-cheatbook](https://github.com/bevy-cheatbook/bevy-cheatbook) | Community guide (check it matches your Bevy version) | no license stated | 2373 / 2025-12-03 | Learning patterns; may lag |
| [NiklasEi/bevy_game_template](https://github.com/NiklasEi/bevy_game_template) | Project template with CI and web build | CC0-1.0 | 1159 / 2026-10-10 | Starting a Bevy game |
| [jakobhellermann/bevy-inspector-egui](https://github.com/jakobhellermann/bevy-inspector-egui) | Live entity and resource inspector | Apache-2.0 | 1659 / 2026-10-17 | Debugging ECS state |
| [rust-unofficial/awesome-rust](https://github.com/rust-unofficial/awesome-rust) | Curated Rust crates and tools | CC0-1.0 | 61045 / 2026-12-03 | Finding a crate before writing one |
| [rui314/mold](https://github.com/rui314/mold) | Fast linker (Linux/macOS) | MIT | 17791 / 2026-10-22 | Not for Windows builds; skip there |
| [mozilla/sccache](https://github.com/mozilla/sccache) | Compile cache | Apache-2.0 | 8036 / 2026-12-03 | Cutting repeated Rust build time |
| [nextest-rs/nextest](https://github.com/nextest-rs/nextest) | Faster Rust test runner | Apache-2.0 | 3428 / 2026-11-29 | Larger test suites |
| [cargo-bins/cargo-binstall](https://github.com/cargo-bins/cargo-binstall) | Install prebuilt cargo tools | GPL-3.0 | 2998 / 2026-12-03 | Skips compiling tools |

## Gotchas
- Install from the official release page or `winget`/`scoop` with the right publisher; copy-paste install one-liners from README files are the common supply-chain route.
- Do not scan or run tools over `Documents` as a whole; scope to the project folder.
- yt-dlp and ffmpeg builds follow the license of the content, not the tool: only use on material you own or have rights to.
- Many CLI tools update monthly; pin with mise or winget export rather than chasing latest.

## Related
- [[pcwin-useful-free-tools]] — Windows tools worth considering
- [[ffmpeg-recipes]] — how to use ffmpeg
- [[obs-recording-settings]] — OBS setup
- [[rust-bevy-lessons]] — Bevy lessons learned
- [[windows-gotchas]] — Windows coding traps
- [[secrets-in-code-and-leak-response]] — what to do on a leak
- [[app-updater-and-supply-chain-security]] — install caution
- [[coding-resources]] — wider coding links

## Sources
- https://github.com/BurntSushi/ripgrep
- https://github.com/gitleaks/gitleaks
- https://github.com/bevyengine/bevy
- GitHub API per repo, read 2026-12-03
