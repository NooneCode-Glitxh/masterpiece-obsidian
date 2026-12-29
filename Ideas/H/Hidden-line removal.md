---
type: idea
words: 863
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1373428236"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-05
made: build.py
aliases:
  - "Hidden-line removal"
image: "https://upload.wikimedia.org/wikipedia/commons/d/d9/Obj_lineremoval.png"
---

# Hidden-line removal

![Hidden-line removal|360](https://upload.wikimedia.org/wikipedia/commons/d/d9/Obj_lineremoval.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Obj_lineremoval.png)*

In 3D computer graphics, solid objects are usually modeled by polyhedra. A face of a polyhedron is a planar polygon bounded by straight line segments, called edges. Curved surfaces are usually approximated by a polygon mesh. Computer programs for line drawings of opaque objects must be able to decide which edges or which parts of the edges are hidden by an object itself or by other objects, so that those edges can be clipped during [[Rendering (computer graphics)|rendering]]. This problem is known as **hidden-line removal**.

The first known solution to the hidden-line problem was devised by L. G. Roberts in 1963. However, it severely restricts the model: it requires that all objects be convex. Ruth A. Weiss of Bell Labs documented her 1964 solution to this problem in a 1965 paper.

In 1966 Ivan E. Sutherland listed 10 unsolved problems in computer graphics. Problem number seven was *"hidden-line removal"*. In terms of computational complexity, this problem was solved by Frank Devai in 1986.

Models, e.g. in computer-aided design, can have thousands or millions of edges. Therefore, a computational-complexity approach expressing resource requirements (such as time and memory) as the function of problem sizes is crucial. Time requirements are particularly important in interactive systems.

Problem sizes for hidden-line removal are the total number of the edges of the model and the total number of the visible segments of the edges. Visibility can change at the intersection points of the images of the edges. Let denote the total number of the intersection points of the images of the edges. Both and in the worst case, but usually .

## Algorithms

Hidden-line algorithms published before 1984 divide edges into line segments by the intersection points of their images, and then test each segment for visibility against each face of the model. Assuming a model of a collection of polyhedra with the boundary of each topologically equivalent to a sphere and with faces topologically equivalent to disks, according to Euler's formula, there are Θ(*n*) faces. Testing Θ(*n*2) line segments against Θ(*n*) faces takes Θ(*n*3) time in the worst case. Appel's algorithm is also unstable, because an error in visibility will be propagated to subsequent segment endpoints.

Ottmann and Widmayer

and Ottmann, Widmayer and Wood

proposed *O*((*n* + *k*) log2 *n*)-time hidden-line algorithms. Then Nurmi improved the running time to *O*((*n* + *k*) log *n*). In the worst case, these algorithms take Θ(*n*2 log2 *n*) and Θ(*n*2 log *n*) time respectively, but they can be faster in practice if *k* is less than quadratic.

Any hidden-line algorithm has to determine the union of Θ(*n*) hidden intervals on *n* edges in the worst case. As Ω(*n* log *n*) is a lower bound for determining the union of *n* intervals,

it appears that the best one can hope to achieve is Θ(*n*2 log *n*) worst-case time, and hence Nurmi's algorithm is optimal.

However, the log *n* factor was eliminated by Devai, who raised the open problem whether the same optimal *O*(*n*2) upper bound existed for hidden-surface removal. This problem was solved by McKenna in 1987.

The intersection-sensitive algorithms are mainly known in the computational-geometry literature. The quadratic upper bounds are also appreciated by the computer-graphics literature: Ghali notes that the algorithms by Devai and McKenna *"represent milestones in visibility algorithms"*, breaking a theoretical barrier from *O*(*n*2 log *n*) to *O*(*n*2) for processing a scene of *n* edges.

The other open problem, raised by Devai, of whether there exists an *O*(*n* log *n* + *v*)-time hidden-line algorithm, where *v*, as noted above, is the number of visible segments, is still unsolved at the time of writing.

## Parallel algorithms

In 1988 Devai proposed an *O*(log *n*)-time parallel algorithm using *n*2 processors for the hidden-line problem under the concurrent read, exclusive write (CREW) parallel random-access machine (PRAM) model of computation. As the product of the processor number and the running time is asymptotically greater than Θ(*n*2), the sequential complexity of the problem, the algorithm is not work-optimal, but it demonstrates that the hidden-line problem is in the complexity class NC, i.e., it can be solved in polylogarithmic time by using a polynomial number of processors.

Hidden-surface algorithms can be used for hidden-line removal, but not the other way around. Reif and Sen proposed an *O*(log4 *n*)-time algorithm for the hidden-surface problem, using *O*((*n* + *v*)/log *n*) CREW PRAM processors for a restricted model of polyhedral terrains, where *v* is the output size.

In 2011 Devai published an *O*(log *n*)-time hidden-surface, and a simpler, also *O*(log *n*)-time, hidden-line algorithm. The hidden-surface algorithm, using *n*2/log *n* CREW PRAM processors, is work-optimal.

The hidden-line algorithm uses *n*2 exclusive read, exclusive write (EREW) PRAM processors. The EREW model is the PRAM variant closest to real machines. The hidden-line algorithm does *O*(*n*2 log *n*) work, which is the upper bound for the best sequential algorithms used in practice.

Cook, Dwork and Reischuk gave an Ω(log *n*) lower bound for finding the maximum of *n* integers allowing infinitely many processors of any PRAM without simultaneous writes. Finding the maximum of *n* integers is constant-time reducible to the hidden-line problem by using *n* processors. Therefore, the hidden-line algorithm is time optimal.

## See also

- [[Back-face culling]]
- [[Elite (video game)]]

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

---
Text from Wikipedia, "Hidden-line removal", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1373428236), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
