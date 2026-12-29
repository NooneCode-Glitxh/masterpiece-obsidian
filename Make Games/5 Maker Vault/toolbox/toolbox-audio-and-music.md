---
description: 'GitHub repos for JUCE plugin work and audio DSP: Pamplejuce template, pluginval, CLAP, melatonin modules, chowdsp_utils, Surge and sst libraries, awesome-juce and awesome-audio-dsp lists, with licenses (many GPL) and freshness. Read before starting or shipping a plugin.'
tags: [toolbox, audio, juce, music]
updated: 2026-12-03
---
# Toolbox: audio and music

Stars and last push from the GitHub API on 2026-12-03. Licenses matter more here than anywhere else in the toolbox: a lot of the best DSP code is GPL.

## How-to / examples

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [sudara/pamplejuce](https://github.com/sudara/pamplejuce) | JUCE + CMake plugin template with GitHub Actions build, test and signing hooks | MIT | 787 / 2026-10-26 | Starting any new plugin |
| [sudara/awesome-juce](https://github.com/sudara/awesome-juce) | Curated list of JUCE modules and learning links | MIT | 1369 / 2026-12-03 | Before writing a UI or DSP helper |
| [BillyDM/awesome-audio-dsp](https://github.com/BillyDM/awesome-audio-dsp) | Curated DSP books, papers, code | CC0-1.0 | 1486 / 2026-10-08 | Looking up an algorithm |
| [Tracktion/pluginval](https://github.com/Tracktion/pluginval) | Plugin validator run from CLI or CI | GPL-3.0 (running it on your plugin is fine) | 626 / 2026-10-15 | Before every release; strictness level 5+ |
| [free-audio/clap-validator](https://github.com/free-audio/clap-validator) | Validator for CLAP plugins | MIT | 113 / 2026-11-29 | If a CLAP build is added |
| [free-audio/clap](https://github.com/free-audio/clap) | CLAP plugin format headers | MIT | 2384 / 2026-12-02 | Shipping CLAP next to VST3 |
| [free-audio/clap-juce-extensions](https://github.com/free-audio/clap-juce-extensions) | Adds a CLAP target to a JUCE plugin | MIT | 215 / 2026-11-17 | Same |
| [sudara/melatonin_inspector](https://github.com/sudara/melatonin_inspector) | In-plugin UI inspector (like browser dev tools) | MIT | 299 / 2026-11-30 | Debugging layout and repaint cost |
| [sudara/melatonin_blur](https://github.com/sudara/melatonin_blur) | Fast shadows and blur for JUCE UIs | MIT | 167 / 2026-12-02 | Soft shadows without frame drops |
| [sudara/melatonin_perfetto](https://github.com/sudara/melatonin_perfetto) | Perfetto tracing inside JUCE | no license stated by API | 73 / 2026-10-11 | Profiling UI jank; ask before shipping its code |
| [Chowdhury-DSP/chowdsp_utils](https://github.com/Chowdhury-DSP/chowdsp_utils) | Many JUCE helpers (filters, parameters, presets, effects) | custom/multiple, not checked | 383 / 2026-11-25 | Preset and parameter plumbing |
| [surge-synthesizer/sst-filters](https://github.com/surge-synthesizer/sst-filters) | Filter models from Surge | GPL-3.0 | 34 / 2026-11-30 | Reference or a GPL plugin only |
| [surge-synthesizer/sst-effects](https://github.com/surge-synthesizer/sst-effects) | Effects library from Surge | GPL-3.0 | 18 / 2026-12-01 | Same |
| [surge-synthesizer/surge](https://github.com/surge-synthesizer/surge) | Full open-source synth; best real-world JUCE-era code to read | GPL-3.0 | 4197 / 2026-11-29 | Learning how a pro plugin handles state and voices |
| [Chowdhury-DSP/BYOD](https://github.com/Chowdhury-DSP/BYOD) | Open guitar distortion plugin | GPL-3.0 | 599 / 2025-08-14 | Reading how modules and presets are built |
| [DISTRHO/DPF](https://github.com/DISTRHO/DPF) | Lightweight plugin framework, alternative to JUCE | ISC | 886 / 2026-12-02 | A tiny plugin with no JUCE license question |
| [Tracktion/tracktion_engine](https://github.com/Tracktion/tracktion_engine) | DAW engine on JUCE | custom (not checked) | 1474 / 2026-12-03 | Only if building a DAW-like tool |
| [juce-framework/JUCE](https://github.com/juce-framework/JUCE) | The framework | custom (JUCE license, check tier) | 9199 / 2026-12-03 | Always pin a tagged release |

Not on that list: `mtytel/vital` (last push 2023-05-25), `Ableton/link` (custom license, only needed for sync).

## Gotchas
- Surge, sst-*, BYOD, AnalogTapeModel and pluginval are GPL-3.0. Reading them is free; copying their code into a closed plugin is not allowed. Learn the idea, write your own.
- JUCE itself is under its own license with revenue tiers; read it before selling a plugin.
- Do not run random plugin-related executables or installers; build from source in a scratch folder and read the CMake first.
- melatonin modules and chowdsp_utils change often; pin commits in CMake `FetchContent`.

## Related
- [[juce-audio-thread-realtime-rules]] — what these helpers must obey
- [[juce-dsp-building-blocks-cookbook]] — DSP pieces to reach for
- [[juce-parameters-state-and-presets]] — parameters done safely
- [[juce-plugin-editor-ui-performance]] — melatonin tools in context
- [[plugin-testing-formats-and-shipping]] — pluginval and CI
- [[fl-studio-plugin-host-behavior]] — host quirks
- [[software-licenses-and-mod-permissions]] — GPL rules
- [[music-samples-and-beat-rights]] — sample licensing

## Sources
- https://github.com/sudara/pamplejuce
- https://github.com/Tracktion/pluginval
- https://github.com/BillyDM/awesome-audio-dsp
- GitHub API per repo, read 2026-12-03
