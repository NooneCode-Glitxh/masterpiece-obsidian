---
type: idea
words: 161
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1308820174"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-08-31
made: build.py
aliases:
  - "Texture atlas"
---

# Texture atlas

In computer graphics, a **texture atlas** (also called a **spritesheet** or an **image sprite** in 2D game development) is an image containing multiple smaller images, usually packed together to reduce overall dimensions. An atlas can consist of uniformly-sized images or images of varying dimensions. A sub-image is drawn using custom texture coordinates to pick it out of the atlas.

## Benefits

In an application where many small textures are used frequently, it is often more efficient to store the textures in a texture atlas which is treated as a single unit by the graphics hardware. This reduces both the disk I/O overhead and the overhead of a context switch by increasing memory locality. Careful alignment may be needed to avoid bleeding between sub textures when used with mipmapping and texture compression.

In web development, images are packed into a sprite sheet to reduce the number of image resources that need to be fetched in order to display a page.

## Gallery

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- SDK White Paper Improve Batching Using Texture Atlases, Nvidia: <http://download.nvidia.com/developer/NVTextureSuite/Atlas_Tools/Texture_Atlas_Whitepaper.pdf>
- Implementing image sprites in CSS, Mozilla Development Network: <https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Images/Implementing_image_sprites_in_CSS>

---
Text from Wikipedia, "Texture atlas", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1308820174), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
