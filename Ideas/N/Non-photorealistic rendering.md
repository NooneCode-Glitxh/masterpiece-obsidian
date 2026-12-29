---
type: idea
words: 1147
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1391931647"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-16
made: build.py
aliases:
  - "Non-photorealistic rendering"
image: "https://upload.wikimedia.org/wikipedia/commons/1/1a/Toon_Shader.jpg"
---

# Non-photorealistic rendering

![Non-photorealistic rendering|360](https://upload.wikimedia.org/wikipedia/commons/1/1a/Toon_Shader.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Toon_Shader.jpg)*

**Non-photorealistic rendering** (**NPR**) is an area of computer graphics that focuses on enabling a wide variety of expressive styles for digital art, in contrast to traditional computer graphics, which focuses on photorealism. NPR is inspired by other artistic modes such as painting, drawing, technical illustration, and animated cartoons. NPR has appeared in movies and video games in the form of [[Cel shading|cel-shaded animation]] (also known as "toon" shading) as well as in scientific visualization, architectural illustration and experimental animation.

## History and criticism of the term

The term *non-photorealistic rendering* is believed to have been coined by the SIGGRAPH 1990 papers committee, who held a session entitled "Non Photo Realistic Rendering".

The term has received some criticism:
- The term "photorealism" has different meanings for graphics researchers (see "photorealistic rendering") and artists. For artists—who are the target consumers of NPR techniques—it refers to a school of painting that focuses on reproducing the effect of a camera lens, with all the distortion and hyper-reflections that it creates. For graphics researchers, however, it refers to an image that is visually indistinguishable from reality. In fact, graphics researchers lump the kinds of visual distortions that are used by photorealist painters into "non-photorealism".
- Describing something by what it is *not* is problematic. Equivalent (made-up) comparisons might be "non-elephant biology" or "non-geometric mathematics". NPR researchers have stated that they expect the term will disappear eventually and be replaced by the now more general term "computer graphics", with "photorealistic graphics" being the term used to describe "traditional" computer graphics.
- Many techniques that are used to create 'non-photorealistic' images are not [[Rendering (computer graphics)|rendering]] techniques. They are modelling techniques, or post-processing techniques. While the latter are coming to be known as 'image-based rendering', sketch-based modelling techniques, cannot technically be included under this heading, which is very inconvenient for conference organisers.

The first conference on non-photorealistic animation and rendering included a discussion of possible alternative names. Among those suggested were "expressive graphics", "artistic rendering", "non-realistic graphics", "art-based rendering", and "psychographics". All of these terms have been used in various research papers on the topic, but the "non-photorealistic" term seems to have nonetheless taken hold.

The first technical meeting dedicated to NPR was the ACM-sponsored Symposium on Non-Photorealistic Rendering and Animation(NPAR) in 2000. NPAR is traditionally co-located with the Annecy Animated Film Festival, running on even- numbered years. From 2007 onward, NPAR began to also run on odd-numbered years, co-located with ACM SIGGRAPH.

## 3D

Three-dimensional NPR is the style that is most commonly seen in video games and movies. The output from this technique is almost always a 3D model that has been modified from the original input model to portray a new artistic style. In many cases, the geometry of the model is identical to the original geometry, and only the material applied to the surface is modified. With increased availability of programmable GPU's, shaders have allowed NPR effects to be applied to the rasterised image that is to be displayed to the screen. The majority of NPR techniques applied to 3D geometry are intended to make the scene appear two-dimensional.

NPR techniques for 3D images include [[Cel shading|cel shading]] and [[Gooch shading]].

Many methods can be used to draw stylized outlines and strokes from 3D models, including occluding contours and Suggestive contours.

For enhanced legibility, the most useful technical illustrations for technical communication are not necessarily photorealistic. Non-photorealistic renderings, such as exploded view diagrams, greatly assist in showing placement of parts in a complex system.

Cartoon rendering, also called [[Cel shading|cel shading]] or toon shading, is a non-photorealistic rendering technique used to give 3D computer graphics a flat, cartoon-like appearance. Its defining feature is the use of distinct shading colors rather than smooth gradients, producing a look reminiscent of comic books or animated films. This technique is often used to blend 3D objects and environments with 2D hand-animated elements while maintaining a consistent look. Treasure Planet movie by Disney is an example of blending these techniques.

## 2D

The input to a two dimensional NPR system is typically an image or video. The output is typically an artistic rendering of that input imagery (for example in a watercolor, painterly or sketched style), although some 2D NPR serves non-artistic purposes, such as data visualization.

The artistic rendering of images and video (often referred to as *image stylization*) traditionally focused upon heuristic algorithms that seek to simulate the placement of brush strokes on a digital canvas.

Arguably, the earliest example of 2D NPR is Paul Haeberli's 'Paint by Numbers' at SIGGRAPH 1990. This (and similar interactive techniques) provides the user with a canvas that they can "paint" on using the cursor — as the user paints, a stylized version of the image is revealed on the canvas. This is especially useful for people who want to simulate different sizes of brush strokes according to different areas of the image.

Subsequently, basic image processing operations using gradient operators or statistical moments were used to automate this process and minimize user interaction in the late nineties (although artistic control remains with the user via setting parameters of the algorithms). This automation enabled practical application of 2D NPR to video, for the first time in the living paintings of the movie *What Dreams May Come* (1998).

More sophisticated image abstraction techniques were developed in the early 2000s harnessing computer vision operators, such as image salience, or segmentation operators to drive stroke placement. Around this time, machine learning began to influence image stylization algorithms, notably image analogy that could learn to mimic the style of an existing artwork.

The advent of deep learning has rekindled activity in image stylization, notably with neural style transfer (NST) algorithms that can mimic a wide gamut of artistic styles from single visual examples. These algorithms underpin mobile apps capable of similar effects, such as Prisma.

In addition to the above stylization methods, a related class of techniques in 2D NPR address the simulation of artistic media. These methods include simulating the diffusion of ink through different kinds of paper, and also of pigments through water for simulation of watercolor.

## Artistic rendering

**Artistic rendering** is the application of visual art styles to rendering. For photorealistic rendering styles, the emphasis is on accurate reproduction of light-and-shadow and the surface properties of the depicted objects, composition, or other more generic qualities. When the emphasis is on unique interpretive rendering styles, visual information is interpreted by the artist and displayed accordingly using the chosen art medium and level of abstraction in abstract art. In computer graphics, interpretive rendering styles are known as non-photorealistic rendering styles, but may be used to simplify technical illustrations. Rendering styles that combine photorealism with non-photorealism are known as hyperrealistic rendering styles.

## Notable films and games

This section lists some notable uses of NPR techniques in films, games and software. See cel-shaded animation for a list of uses of toon-shading in games and movies.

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

- Non-photorealistic rendering: a critical examination and proposed system: <https://eprints.mdx.ac.uk/6723/>
- npar, www.npar.org: <http://www.npar.org>
- Site officiel du Festival et du Marché international du film danimation dAnnecy, www.annecy.org: <http://www.annecy.org>
- Archived copy, siggraph.org: <http://siggraph.org/>
- Treasure Planets Animation Was Even More 3D Than It Seems, SlashFilm: <https://www.slashfilm.com/1168766/treasure-planets-animation-was-even-more-3d-than-it-seems/>
- State of the Art: A Taxonomy of Artistic Stylization Techniques for Images and Video: <https://hal.inria.fr/hal-00781502/file/Kyprianidis_2013_SAT.pdf>
- Heres How Peter Parker Factors into Spider-Man: Into the Spider-Verse, Collider: <https://collider.com/peter-parker-spider-man-into-the-spider-verse-details/>
- Spider-Verse: Enigmatic New Villain The Spot Unveiled With First Look Image at Annecy, Variety: <https://variety.com/2022/film/news/spider-verse-the-spot-sony-annecy-1235292383/>

---
Text from Wikipedia, "Non-photorealistic rendering", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1391931647), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
