---
description: 'AI image tools for game devs and designers (Recraft, FLUX, SDXL/ComfyUI, Scenario, fal): what each is best at, free-tier limits, commercial terms per vendor, and tricks for keeping a consistent look across many assets. Read before generating icons, concept art, textures or sprites for anything you ship or sell.'
tags: [ai-for-creators, image, textures]
updated: 2026-12-03
---
# AI image and texture tools

Recraft is available through an MCP connector; the rest are options. This note is about what each tool is for and what the license lets you do. Copyright side: [[ai-generated-content-rights]]. Platform disclosure: [[aic-rules-and-disclosure]].

## Recommendations
- Logos and icons: vector output first (Recraft), see [[real-art-routes]].
- Modrinth gallery/icon art cannot be AI-made, so mod pages need hand-made art or real screenshots ([[aic-rules-and-disclosure]]).
- Platform forms are always answered truthfully ([[ai-generated-content-rights]]).

## How-to / examples
| Tool | Best at | Terms and limits (2026) |
|---|---|---|
| Recraft | Vector logos/icons, SVG out, saved Styles from 1-10 reference images, vectorize, background tools | Free plan: images public, owned by Recraft, not licensed commercially; 3 uploads/day, up to 2 images per prompt [src]. Paid: Basic $12/mo (1,000 credits), Pro from $20/mo (2,000), commercial rights and private images while subscribed [src, 2026] |
| FLUX (Black Forest Labs) | Photoreal and clean general images, strong prompt following, edit-by-instruction (Kontext) | API and Playground outputs have commercial rights, included in the per-image price [src]. Open weights: FLUX.2 klein 4B is Apache 2.0 (free commercial). klein 9B, FLUX.2 dev, Kontext dev are non-commercial and need a BFL license [src] |
| SDXL / ComfyUI | Full control: LoRAs, ControlNet, img2img, batch, seamless tiling. Runs locally, no per-image cost | License depends on the checkpoint; read each model card. Not checked per model |
| Scenario | Game-asset focus: train a style on your own art, keep it for a whole project | Plan prices and terms not checked. Test with a small job before paying |
| fal | One API for many models (FLUX, image-to-3D, video, audio); pay per use | Billed per megapixel. FLUX 3 Image listed at $0.048 per 1 MP image and FLUX 3 Klein at $0.009 [secondary, Oct 2026]. Check fal's pricing page before a batch |

### Pick by job
- Icon pack or logo: Recraft with a saved Style, then hand-fix in Affinity.
- Concept art for mood: FLUX or any model, never shipped as final.
- Seamless textures: generate, then check tiling in Krita wrap mode or Blender; see ([[blender-uv-baking-and-texturing]]).
- Sprites: generate a sheet, cut into pieces, palette-reduce. Raw output rarely reads at 32 px.
- Local batch work with no credits: ComfyUI on your own GPU.

### Consistency tricks
- One saved style or LoRA per project; never mix models inside one asset pack.
- Fix the prompt skeleton ("subject, style words, background, lighting"), change only the subject.
- Same seed plus same size when varying one detail.
- Reference image (img2img, Kontext, Recraft style) beats longer prompts.
- Generate on a flat background, remove it later; edges are cleaner than asking for transparency.
- Look at a contact sheet of the whole set before accepting; one odd piece breaks the pack.

## Gotchas
- Text inside images is usually wrong. Check every letter, or add text in a layout tool.
- Free tiers change often. Recraft free-plan daily credit amounts were not on the docs page; third parties disagree.
- "Commercial rights" from the tool is a contract term. It does not make raw output copyrightable ([[ai-generated-content-rights]]).
- Do not generate real people, brand logos or "in the style of [living artist]" for products.
- Hosted models can be retired. Keep the prompt, seed, model name and version next to each saved asset.

## Related
- [[real-art-routes]] — Recraft and the non-AI route table
- [[ai-generated-content-rights]] — ownership and what to claim
- [[aic-rules-and-disclosure]] — platform rules for AI art
- [[aic-3d-and-animation]] — image-to-3D comes next
- [[free-game-assets]] — free human-made alternatives
- [[toolbox-design-and-3d]] — design tool list
- [[toolbox-local-ai]] — running image models locally

## Sources
- https://www.recraft.ai/docs/plans-and-billing/paid-plans — plan prices, commercial rights, checked 2026-12-03
- https://www.recraft.ai/docs/plans-and-billing/free-plan — free limits, public images, checked 2026-12-03
- https://help.bfl.ai/articles/4375863104-can-i-use-the-api-for-a-commercial-application — BFL commercial table, checked 2026-12-03
- https://fal.ai/docs/documentation/model-apis/pricing — per-megapixel billing; figures via search summaries, checked 2026-12-03
