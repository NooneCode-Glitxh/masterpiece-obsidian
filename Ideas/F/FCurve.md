---
type: idea
words: 189
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1263149079"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2024-12-15
made: build.py
aliases:
  - "FCurve"
---

# FCurve

An **FCurve** (also written **f-curve**) is a function curve or the graph of a function. An example of a FCurve is a spline.

In the field of [[Computer animation|computer animation]] and especially in animation editors, e.g. Maya, an FCurve is an animation curve with a set of keyframes, which are represented as points, curve segments between keys, and tangents that control how curve segments enter and exit a key. These keys are laid out on a graph that displays their position relative to zero. One can have keys that are either positive or negative values.

This visual graph of keyframes allows one to see the value of the key and its interpolation to the next key, which shows the animation "ease ins" and "ease outs".

**F-Curves support various interpolation methods, including:**

- Linear Interpolation: Creates a straight line between keyframes, resulting in uniform motion.
- Bézier Interpolation: Provides smooth transitions by allowing control over the tangents, enabling more complex motion profiles.
- Custom Interpolation: Animators can manipulate the curve manually to achieve specific motion dynamics, such as quick starts or slow finishes, by adjusting the handles of the Bézier curves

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

- Introduction - Blender 4.1 Manual, docs.blender.org: <https://docs.blender.org/manual/en/latest/editors/graph_editor/fcurves/introduction.html>
- What is the equation of an F Curve?, Blender Stack Exchange: <https://blender.stackexchange.com/questions/274744/what-is-the-equation-of-an-f-curve>
- Introduction - Blender 4.2 Manual, docs.blender.org: <https://docs.blender.org/manual/en/latest/editors/graph_editor/fcurves/introduction.html>

---
Text from Wikipedia, "FCurve", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1263149079), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
