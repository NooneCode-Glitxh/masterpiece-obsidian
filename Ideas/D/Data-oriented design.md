---
type: idea
words: 430
sources: 6
source: "https://en.wikipedia.org/w/index.php?oldid=1330544974"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-01-01
made: build.py
aliases:
  - "Data-oriented design"
---

# Data-oriented design

In computing, **data-oriented design** is a program optimization approach motivated by efficient usage of the CPU cache, often used in video game development. The approach is to focus on the data layout, separating and sorting fields according to when they are needed, and to think about transformations of data. Proponents include Mike Acton, Scott Meyers, and Jonathan Blow.

The parallel array (or structure of arrays) is the main example of data-oriented design. It is contrasted with the *array of structures* typical of object-oriented designs.

The definition of data-oriented design as a programming paradigm can be seen as contentious as many believe that it can be used side by side with another paradigm, but due to the emphasis on data layout, it is also incompatible with most other paradigms.

## Motives

These methods became especially popular in the mid to late 2000s during the seventh generation of video game consoles that included the IBM PowerPC based PlayStation 3 (PS3) and Xbox 360 consoles. Historically, game consoles often have relatively weak central processing units (CPUs) compared to the top-of-line desktop computer counterparts. This is a design choice to devote more power and transistor budget to the graphics processing units (GPUs). For example, the 7th generation CPUs were not manufactured with modern out-of-order execution processors, but instead use in-order processors with high clock speeds and deep pipelines. In addition, most types of computing systems have main memory located hundreds of clock cycles away from the processing elements. Furthermore, as CPUs have become faster alongside a large increase in main memory capacity, there is massive data consumption that increases the likelihood of cache misses in the shared bus, otherwise known as Von Neumann bottlenecking. Consequently, locality of reference methods have been used to control performance, requiring improvement of memory access patterns to fix bottlenecking. Some of the software issues were also similar to those encountered on the Itanium, requiring loop unrolling for upfront scheduling.

## Contrast with object orientation

The claim is that traditional object-oriented programming (OOP) design principles result in poor data locality, more so if runtime polymorphism (dynamic dispatch) is used (which is especially problematic on some processors). Although OOP appears to "organise code around data", it actually organises source code around data types rather than physically grouping individual fields and arrays in an efficient format for access by specific functions. Moreover, it often hides layout details under abstraction layers, while a data-oriented programmer wants to consider this first and foremost.

## See also

- CPU cache
- Data-driven programming
- Entity component system
- Memory access pattern
- [[Video game development]]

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

- Data-oriented design, Data-Oriented Design (Or Why You Might Be Shooting: <http://gamesfromwithin.com/data-oriented-design>
- CppCon 2014: Mike Acton "Data-Oriented Design and C++", YouTube: <https://www.youtube.com/watch?v=rX0ItVEVjHc>
- code::dive conference 2014 - Scott Meyers: Cpu Caches and Why You Care, YouTube: <https://www.youtube.com/watch?v=WDIkqP4JbkE>
- Data-Oriented Design, www.dataorienteddesign.com: <https://www.dataorienteddesign.com/dodbook/>
- INTEL ® HPC DEVELOPER CONFERENCE FUEL YOUR INSIGHT IMPROVE VECTORIZATION EFFICIENCY USING INTEL SIMD DATA LAYOUT TEMPLATE (INTEL SDLT): <https://www.intel.com/content/dam/www/public/us/en/documents/presentation/improving-vectorization-efficiency.pdf>
- Whats wrong with Object-Oriented Design? Wheres the harm in it?: <http://www.dataorienteddesign.com/dodmain/node17.html>

---
Text from Wikipedia, "Data-oriented design", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1330544974), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
