---
description: 'What runs local LLMs, image and speech models on an AMD RX 9070 XT (gfx1201) on Windows in December 2026: Ollama, llama.cpp Vulkan and HIP, Lemonade, LM Studio, ROCm PyTorch for ComfyUI, whisper.cpp, stable-diffusion.cpp, with doc-sourced support status and what is unverified. Read before installing any local AI tool.'
tags: [toolbox, ai, amd, ollama, comfyui, windows]
updated: 2026-12-03
---
# Toolbox: local AI on an AMD RX 9070 XT (Windows)

Support status below is read from official docs and repos on 2026-12-03 [src]. **Nothing was run on a test machine for this note**, so "documented" is not "works here". Hardware setup is in [[pcwin-amd-gpu-setup]].

## Recommendations
- $0 spend, local only where possible. Prefer the Vulkan route first: it needs no ROCm install.
- Test each tool with one small model and check the GPU is used (Ollama: `ollama ps` shows `100% GPU`, see [[persona-bot-model-costs-and-ollama]]).

## How-to / examples
### Status table (RX 9070 XT = gfx1201, RDNA4)
| Task | Tool | Route | Status from docs |
|---|---|---|---|
| LLM chat | [ollama/ollama](https://github.com/ollama/ollama) (v0.40.19, MIT, 189004 stars) | Windows ROCm list vs Vulkan | Docs' Windows ROCm list names RX 7000 and PRO W7000 only; gfx1201 appears in the Linux table only. Vulkan is described as extra GPU support on Windows and Linux, on by default, not called experimental. `OLLAMA_VULKAN=0` turns it off. [src] |
| LLM chat | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) (MIT, 137137 stars) | Vulkan | `cmake -B build -DGGML_VULKAN=ON` documented for Windows. [src] |
| LLM chat | llama.cpp | HIP | Windows HIP build documented with example target gfx1100; gfx1201 not mentioned in that section; `HSA_OVERRIDE_GFX_VERSION` not supported on Windows. [src] |
| All-in-one server | [lemonade-sdk/lemonade](https://github.com/lemonade-sdk/lemonade) (v2026.49.0, Apache-2.0, 6326 stars) | Vulkan or ROCm | Page lists RDNA4 gfx120X on Windows for ROCm, including RX 9070 and 9070 XT; Vulkan for AMD generally. LLMs, whisper.cpp, stable-diffusion.cpp, kokoro. OpenAI-style API; also Ollama and Anthropic APIs mentioned. [src] |
| LLM app | LM Studio | Vulkan / ROCm runtimes | Its system-requirements page does not mention AMD GPUs. Not checked further. |
| Image gen | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) (GPL-3.0, 149803 stars) | ROCm PyTorch | docs/installation.md has a Windows AMD section: Windows 11, Python 3.13, pip from `https://stable.repo.amd.com/rocm/whl-next/` with `torch[device-gfx1201]` for RX 9070 / XT. [src] |
| PyTorch on Windows | AMD ROCm docs | ROCm 7.2.1 | Lists RX 9070 / 9070 XT (gfx1201), PyTorch 2.9, Python 3.12, Windows 11 only; says the full ROCm stack is not yet supported on Windows. [src] |
| Image gen | [leejet/stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp) (MIT, 8190 stars) | Vulkan | Lemonade lists Vulkan and ROCm for it. Own docs not read. |
| Speech to text | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Vulkan | README lists Vulkan (`-DGGML_VULKAN=1`). [src] |
| Text to speech | [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) (GPL-3.0, 6510 stars) | CPU | Original [rhasspy/piper](https://github.com/rhasspy/piper) is **archived**; GPL license on the new one |

Version mismatch to resolve: ROCm's compatibility page says Python 3.12 / PyTorch 2.9, while ComfyUI's docs say Python 3.13 and a `torch 2.13+rocm10.0.0` wheel. They are different AMD wheel channels (whl-next); pick the one ComfyUI documents and recheck both pages before installing.

### Helpers
| Repo | What | License | Stars / push |
|---|---|---|---|
| [mostlygeek/llama-swap](https://github.com/mostlygeek/llama-swap) | Swap models on demand behind one endpoint | MIT | 6377 / 2026-12-03 |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | Chat UI for Ollama and OpenAI-style servers | NOASSERTION (custom) | 160144 / 2026-12-03 |
| [lmstudio-ai/lms](https://github.com/lmstudio-ai/lms) | LM Studio CLI | MIT | 5463 / 2026-12-03 |
| [LostRuins/koboldcpp](https://github.com/LostRuins/koboldcpp) | One-file GGUF runner, KoboldAI UI | AGPL-3.0 | 12443 / 2026-12-02 |
| [YellowRoseCx/koboldcpp-rocm](https://github.com/YellowRoseCx/koboldcpp-rocm) | ROCm fork | AGPL-3.0 | 781 / 2026-07-29 |
| [vosen/ZLUDA](https://github.com/vosen/ZLUDA) | CUDA on non-NVIDIA GPUs | Apache-2.0 | 15254 / 2026-12-01 |
| [patientx/ComfyUI-Zluda](https://github.com/patientx/ComfyUI-Zluda) | ComfyUI fork for ZLUDA | GPL-3.0 | 1012 / 2026-12-03 |
| [lshqqytiger/stable-diffusion-webui-amdgpu](https://github.com/lshqqytiger/stable-diffusion-webui-amdgpu) | A1111 fork for AMD | AGPL-3.0 | 2400 / 2026-03-05 |
| [lllyasviel/Fooocus](https://github.com/lllyasviel/Fooocus) | Simple image UI | GPL-3.0 | 54024 / 2025-12-01 |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | Image UI | Apache-2.0 | 29225 / 2026-12-03 |
| [ikawrakow/ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp) | llama.cpp fork, extra quants | MIT | 3463 / 2026-12-03 |

## Gotchas
- An older Ollama build (0.31.1) was reported unable to use the 9070 XT; Ollama is now 0.40.19. Retest on the current release before assuming either way.
- The ZLUDA-based ComfyUI and A1111 forks pre-date official ROCm Windows wheels; with ROCm PyTorch documented for gfx1201, they are the fallback, not the first try.
- HN, 2026-11-26: "AMD-specific fork of llama.cpp", 450 points. The linked article text could not be read, so its claims are not recorded. Comments gave RDNA4 numbers only for other engines [community]. No direct Vulkan-vs-ROCm comparison on RDNA4 was found.
- Hosted-model option: for small persona bots, a local 14B model through Ollama stays the $0 route; quality tradeoff is in [[persona-bot-model-costs-and-ollama]].
- Reddit was not scanned (blocked). Real-world RX 9070 XT speeds were not measured here.

## Defaults
Suggested test order (an [est], not a result): Ollama on current release with Vulkan, then Lemonade, then ComfyUI with the AMD wheel.

## Related
- [[pcwin-amd-gpu-setup]] — drivers and card setup
- [[persona-bot-model-costs-and-ollama]] — Ollama settings for bots
- [[toolbox-video-and-capture]] — Whisper for captions
- [[toolbox-discord-bots]] — bot libraries
- [[toolbox-design-and-3d]] — image tooling

## Sources
- https://docs.ollama.com/gpu — Windows ROCm list, Vulkan note, checked 2026-12-03
- https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md — Vulkan and HIP build notes, checked 2026-12-03
- https://github.com/lemonade-sdk/lemonade — backends and RDNA4 table, checked 2026-12-03
- https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/docs/compatibility/compatibilityrad/windows/windows_compatibility.html — gfx1201 on Windows, checked 2026-12-03
- https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/docs/installation.md — AMD Windows install, checked 2026-12-03
- https://news.ycombinator.com/item?id=50657265 — HN thread, checked 2026-12-03
- GitHub API repository endpoints — stars, license, push dates, checked 2026-12-03
