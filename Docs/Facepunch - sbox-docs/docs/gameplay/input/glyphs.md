---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/gameplay/input/glyphs.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Glyphs

Input glyphs are an easy way to show users which buttons to press for actions, they automatically adjust for whatever device you're using and return appropriate textures.


```csharp
Texture JumpButton = Input.GetGlyph( "jump" );
```


:::info
 Glyphs can change from users rebinding keys, or switching input devices - so it's worth it just grabbing them every frame.

:::


You can also choose between the default and outlined versions of glyphs, like so:

```csharp
Texture JumpButton = Input.GetGlyph( "jump", InputGlyphSize.Small, true );
```

![PlayStation glyphs using the outline style](./images/playstation-glyphs-using-the-outline-style.png)

To use these quickly and easily in razor, you can use the resulting texture directly in an <Image> panel:

```markup
<Image Texture="@Input.GetGlyph( "jump", InputGlyphSize.Medium, true )" />
```


**Examples**

![Hints using keyboard and mouse](./images/hints-using-keyboard-and-mouse.jpg)

![Hints using an Xbox controller](./images/hints-using-an-xbox-controller.jpg)
