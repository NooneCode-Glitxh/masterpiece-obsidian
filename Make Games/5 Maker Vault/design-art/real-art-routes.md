---
description: 'Tool-by-task table for getting real logo/icon/brand/game art when code drawings are not enough (Recraft, Affinity, Krita, Blender, Figma). Read when asked for a logo, avatar or illustration Claude cannot draw well.'
tags: [design-art]
updated: 2026-12-03
---
# Real art routes

## Recommendations
- Avoid answering a logo/brand/profile-pic request with hand-coded lines and shapes (simple code drawings make poor logos). Pick a route below, produce the art, or say which tool to open.
- Prefer routes that end in vector (SVG) for logos so the [[logo-and-brand-process]] tests can be run at any size.

## How-to / examples
| Task | Route | Why / limits |
|---|---|---|
| Logo or icon as vector from a prompt | Recraft (V4 for production-grade vectors; V2 is the cheapest vector model, for icons and simple illustration) | Outputs editable SVG. Available through an MCP connector (generate_image, vectorize_image). |
| Turn a good raster (PNG/JPG/WEBP) into SVG | Recraft vectorize | From $0.01, or $0.04 with Vectorizer Pro (per Recraft docs). Check result for stray nodes. |
| Keep one brand look across many generations | Recraft V4 Styles: 1-10 reference images, savable styles | Reuse the saved style for the whole pack. |
| Background remove/replace, erase, inpaint, upscale | Recraft edit/background/upscale ops | Inpaint/outpaint/background ops are listed for V3 only. |
| Hand-finish vectors, logo lockups, brand sheets | Affinity (vector + pixel + layout in one app; free for individuals; Windows OK) | Free, so no cost gate. |
| Illustration, concept art, pixel art, textures, animation frames | Krita (free, no trials/subscriptions; 100+ brushes, 9+ engines, wrap-around mode for seamless textures, 2D animation, PSD support) | Painting tool, not a logo tool. |
| 3D characters, props, rendered logo/mascot shots | Blender (no feature claims verified here) | For the Blender MCP, look at the render before delivering. |
| UI mockups, design-to-code handoff, vector illustration via MCP | Figma (MCP has generate_vector_illustration, use_figma) | Not tested here. |
| Game sprites/textures | Krita + dithering/palette tools; see [[moody-game-art]] | Lospec palettes for fixed palettes ([[design-art-resources]]). |

### Licensing check before using generated art commercially
- Recraft Free plan: images are owned by Recraft, public in the community gallery, and NOT licensed for commercial use. Paid plan: full ownership and commercial rights for images made while subscribed (marketing, branding, packaging), kept private.
- Before generating a logo with Recraft, call get_user (MCP) to confirm which account/plan is active and its credits; never switch workspace without the user's confirmation.

## Gotchas
- Generated art with text inside: check every letter.
- Commissioning an artist: not researched here, so no prices or platforms recorded. If Claude cannot make it, say so and offer the options above.

## Related
- [[icon-systems]] — rules to check generated icons against
- [[ai-generated-content-rights]] — who owns AI-generated art from these tools

## Sources
- https://www.recraft.ai/docs (read: models, styles, vectorize, operations)
- https://www.recraft.ai/pricing (read: free vs paid rights)
- https://affinity.studio/ (read: modules, free for individuals, platforms)
- https://krita.org/en/features/ (read)
- Figma/Recraft MCP tool names as listed by the connectors (not independently tested)
