---
type: idea
words: 496
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1355176925"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-20
made: build.py
aliases:
  - "Morph target animation"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3d/Sintel-face-morph.png/500px-Sintel-face-morph.png"
---

# Morph target animation

![Morph target animation|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3d/Sintel-face-morph.png/500px-Sintel-face-morph.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sintel-face-morph.png)*

**Morph target animation**, **per-vertex animation**, **shape interpolation**, **shape keys**, or **blend shapes** is a method of 3D computer animation used together with techniques such as [[Skeletal animation|skeletal animation]]. In a morph target animation, a "deformed" version of a mesh is stored as a series of vertex positions. In each key frame of an animation, the vertices are then interpolated between these stored positions.

## Technique

The "morph target" is a deformed version of a shape. When applied to a human face, for example, the head is first modelled with a neutral expression and a "target deformation" is then created for each other expression. When the face is being animated, the animator can then smoothly morph (or "blend") between the base shape and one or several morph targets. Typical examples of morph targets used in facial animation are a smiling mouth, a closed eye, and a raised eyebrow. Early 3D videogames, such as [[Quake (video game)|Quake]] and [[Crash Bandicoot]] use per-vertex animation for all character animations.

When used for [[Computer facial animation|facial animation]], these morph targets are often referred to as "key poses". The interpolations between key poses when an animation is being rendered, are typically small and simple transformations of movement, rotation, and scale performed by the 3D software.

Not all morph target animation has to be done by actually editing vertex positions. It is also possible to take vertex positions found in skeletal animation and then use those rendered as morph target animation.

An animation composed in one 3D application suite sometimes needs to be transferred to another, as for rendering. Because different 3D applications tend to implement bones and other special effects differently, the morph target technique is sometimes used to transfer animations between 3D applications to avoid export issues.

### Benefits and drawbacks

There are advantages to using morph target animation over [[Skeletal animation|skeletal animation]]. The artist has more control over the movements because they can define the individual positions of the vertices within a keyframe, rather than being constrained by skeletons. This can be useful for animating cloth, skin, and facial expressions because it can be difficult to conform those things to the bones that are required for skeletal animation.

However, there are also disadvantages. Vertex animation is usually a lot more labor-intensive than skeletal animation because every vertex position must be manually manipulated and, for this reason, the number of pre-made target morphs is typically limited.

Also, in methods of rendering where vertices move from position to position [[Inbetweening|in-between frames]], a distortion is created that does not happen when using skeletal animation. This is described by critics of the technique as looking "shaky". On the other hand, this distortion may be part of the desired "look".

For large models, vertex animation requires significant memory and storage as the position of each modified vertex must be stored for each frame.

In contrast, skeletal animation requires only the storage of bone transformations for each frame.

## See also

- [[Morphing]]
- [[Skeletal animation]]
- Machinima
- 3D computer graphics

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

- An Analysis of the Current and Future State of 3D Facial Animation Techniques and Systems: <https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/9923/ETD4934.pdf>
- Anim8or Manual, Chapter 3 Object Editor, Anim8or: <http://www.anim8or.com/learn/manual/3_object_editor.html>
- MDL file format: <http://tfc.duke.free.fr/coding/mdl-specs-en.html>

---
Text from Wikipedia, "Morph target animation", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1355176925), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
