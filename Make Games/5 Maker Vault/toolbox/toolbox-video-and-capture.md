---
description: 'Repos for recording, editing, captioning and clipping video: OBS and its plugins, FFmpeg builds and front ends, lossless cutting, auto-editor, Whisper variants for captions, PySceneDetect, subtitle tools, programmatic video, with license, stars, last push and archived marks. Read when building or tuning a clip pipeline.'
tags: [toolbox, video, obs, ffmpeg, whisper]
updated: 2026-12-03
---
# Toolbox: video and capture

Read from the GitHub API on 2026-12-03 [src]. Nothing installed or run. Settings and recipes live in [[obs-recording-settings]], [[ffmpeg-recipes]] and [[auto-clipping-pipeline]]; this note is the repo list. Whisper on the AMD card is covered in [[toolbox-local-ai]].

## Recommendations
- Local and free first ($0 goal). Everything below is free to run; check the license column before bundling anything into a sold product.
- Lossless cut and stream copy before any re-encode: faster and no quality loss.

## How-to / examples
### Recording
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | OBS | GPL-2.0 | 80471 / 2026-12-03 | |
| [obsproject/obs-websocket](https://github.com/obsproject/obs-websocket) | Remote control (built into OBS now) | GPL-2.0 | 4404 / 2026-11-24 | Drive start/stop/replay-save from a script |
| [obs-websocket-community-projects/obs-websocket-js](https://github.com/obs-websocket-community-projects/obs-websocket-js) | JS client for it | MIT | 774 / 2026-12-03 | A Node bot or tool can save the replay buffer |
| [exeldro/obs-move-transition](https://github.com/exeldro/obs-move-transition) | Move transition and filter | GPL-2.0 | 951 / 2026-12-02 | |
| [exeldro/obs-source-record](https://github.com/exeldro/obs-source-record) | Record one source to its own file | GPL-2.0 | 698 / 2026-11-13 | Game-only track with no overlays |
| [NickeManarin/ScreenToGif](https://github.com/NickeManarin/ScreenToGif) | Screen to GIF recorder and editor | MS-PL | 28037 / 2026-10-14 | Windows; good for README gifs |

### Cut, encode, edit
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [BtbN/FFmpeg-Builds](https://github.com/BtbN/FFmpeg-Builds) | Prebuilt FFmpeg for Windows (API now lists it as FFmpeg-Builds/FFmpeg-Builds) | MIT | 12094 / 2026-12-03 | Repo name moved; check GPL vs LGPL variant before shipping |
| [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | Lossless trim GUI | GPL-2.0 | 46677 / 2026-11-25 | Fast clip trimming |
| [HandBrake/HandBrake](https://github.com/HandBrake/HandBrake) | Transcoder | NOASSERTION | 25230 / 2026-12-03 | |
| [staxrip/staxrip](https://github.com/staxrip/staxrip) | Encoding GUI for Windows | MIT | 3054 / 2026-09-27 | |
| [mltframework/shotcut](https://github.com/mltframework/shotcut) | Editor | GPL-3.0 | 15861 / 2026-12-03 | |
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | Editor | GPL-3.0 | 6253 / 2026-12-03 | |
| [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | Editor | NOASSERTION | 6876 / 2026-12-02 | |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | Python editing | MIT | 15255 / 2026-08-26 | Slow for long clips; fine for glue |
| [kkroening/ffmpeg-python](https://github.com/kkroening/ffmpeg-python) | Python FFmpeg wrapper | Apache-2.0 | 11026 / **2024-08-04** | No push in over two years; calling ffmpeg directly is as simple |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Video from React code | NOASSERTION | 77441 / 2026-12-03 | Custom license: company use may need a paid license; read it first |
| [ffmpegwasm/ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) | FFmpeg in the browser | MIT | 18014 / 2026-09-29 | For web tools |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Downloader | Unlicense | 212626 / 2026-12-03 | Already in [[toolbox-dev-utilities]] |

### Auto-editing and clipping
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | Cuts silence and dead air automatically | Unlicense | 6282 / 2026-11-30 | Good first pass for talking clips |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | Scene cut detection | BSD-3-Clause | 5746 / 2026-12-02 | Splits a long capture into candidates |
| [Anil-matcha/AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) | Open alternative to Opus Clip style tools (per its description) | MIT | 6698 / 2026-11-30 | Code not read; check which APIs it calls before use |
| [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | Shorts automation | MIT | 8238 / 2025-02-10 | Stale (no push in 2026) |

### Captions and speech-to-text
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | C/C++ Whisper; README lists Vulkan, CUDA, OpenVINO, Core ML, ROCm/HIP | MIT | 55836 / 2026-12-01 | Vulkan build flag `-DGGML_VULKAN=1` [src]; Vulkan is the AMD route on Windows |
| [Const-me/Whisper](https://github.com/Const-me/Whisper) | GPGPU Whisper for Windows | MPL-2.0 | 10718 / 2026-09-22 | Backend and AMD behavior not checked |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | CTranslate2 Whisper | MIT | 27213 / 2026-11-25 | Fast on NVIDIA/CPU; AMD GPU path not documented there |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | Word-level timestamps, diarization | BSD-2-Clause | 26461 / 2026-11-21 | Word timing for burned-in captions |
| [Purfview/whisper-standalone-win](https://github.com/Purfview/whisper-standalone-win) | Standalone Windows exes | none shown | 3262 / 2025-11-07 | Running a downloaded exe needs a hash check first |
| [jhj0517/Whisper-WebUI](https://github.com/jhj0517/Whisper-WebUI) | Web UI for subtitles | Apache-2.0 | 2902 / 2025-12-29 | |
| [jianfch/stable-ts](https://github.com/jianfch/stable-ts) | Timestamp-stabilised Whisper. **Archived** | MIT | 2290 / 2026-05-30 | |
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | Subtitle editor (Windows) | MIT | 15213 / 2026-12-03 | Fix captions by hand |

## Gotchas
- whisper.cpp's README capture showed an empty Releases section; plan to build it (Vulkan flag above) or use Lemonade, which bundles it ([[toolbox-local-ai]]).
- Several GPL projects (OBS plugins, LosslessCut, Shotcut) are fine as tools you run. Do not link their code into a closed app.
- HN had a whisper.cpp maintainers thread in Feb 2025 (3 points) [community]; project has stayed active since (push 2026-12-01).

## Related
- [[auto-clipping-pipeline]] — clip flow
- [[ffmpeg-recipes]] — commands
- [[obs-recording-settings]] — encoder settings
- [[davinci-resolve-workflow]] — manual editing
- [[toolbox-local-ai]] — running Whisper on the RX 9070 XT
- [[toolbox-dev-utilities]] — yt-dlp and ffmpeg builds

## Sources
- GitHub API repository endpoints — all rows, checked 2026-12-03
- https://github.com/ggml-org/whisper.cpp — backend list and Vulkan flag, checked 2026-12-03
- https://hn.algolia.com/api/v1/search?query=whisper.cpp — HN thread, checked 2026-12-03
