---
type: idea
words: 2153
sources: 13
source: "https://en.wikipedia.org/w/index.php?oldid=1367030348"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-07-31
made: build.py
aliases:
  - "Virtual human"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2a/Virtual-crashtest.png/500px-Virtual-crashtest.png"
---

# Virtual human

![Virtual human|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2a/Virtual-crashtest.png/500px-Virtual-crashtest.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Virtual-crashtest.png)*

A **virtual human** (also known as a **metahuman** or **digital human**) is a software fictional character or human being. Virtual humans have been created as tools and artificial companions in simulation, video games, film production, human factors, ergonomic and usability studies in various industries (aerospace, automobile, machinery, furniture, etc.), clothing industry, telecommunications (avatars), medicine, etc. These applications require domain-dependent simulation fidelity. A medical application might require an exact simulation of specific internal organs; the film industry requires the highest aesthetic standards, natural movements, and facial expressions; ergonomic studies require faithful body proportions for a particular population segment and realistic locomotion with constraints, etc.

Game engines such as [[Unreal Engine]] via MetaHuman and Unity by acquiring Wētā FX have enabled real-time interactions with digital humans using physically based rendering.

## Research

>

Research on virtual humans involves interdisciplinary collaboration of activities such as machine learning, game development, and artificial neuroscience.

- *Anatomy* *and geometry*: modeling a human body using 3D scanners, digitizers and software tools.
- *Hair* *and skin generation, representation, and rendering*. Accurate and performant simulation requires modern computer graphics techniques such as compute and tessellation shaders.
- *[[Skeletal animation]]* and physically based animation in response to environment interaction. Methods include behavior trees selecting parametric keyframe sets, procedural inverse kinematics, or neural-network driven locomotion control. A common way of obtaining reference data is through [[Motion capture|motion capture]]

- *Body surface animation and deformation or skinning*, simulating [[Soft-body dynamics|deformation of visible body surface]] with respect to the movement of the underlying skeleton structure.
- [[Computer facial animation|*Facial animation*]], playing an essential role for human communication. Two mainstream facial animation approaches exist: parametrized models and muscle models.
- *Walking* *or gait generation*, which should generate natural-looking walking motion based on a given trajectory and velocity.
- *Obstacle avoidance*, task of satisfying some control objective subject to non-intersection or non-collision position constraints in order to find the optimal trajectory for walking while avoiding obstacles
- *Grasping*, which should produce the best arm and hand motion to grab an object. Grasping is often preceded by **reaching**, which is highly dependent on head and trunk control, as well as eye control and gaze.
- *Behavior*, striving to give more character and personality to the animation, thus making it look more natural and personalized than mechanics-based animations. For example, speech gesture generation.

## Types

There are several ways of categorising virtual humans.

- Control: Controlled by the user or the machine ([[Non-player character|NPC]]).

- Purpose:
- Influencing audiences on digital channels (Virtual influencer). Example: Lil Miquela.

- Assisting audiences on digital channels (Virtual assistant). Example: Lu is both the face of Magazine Luiza and assists users by addressing their queries and resolving problems through their Instagram channel.

- Providing a graphical representation of the user in a virtual environment ([[Avatar (computing)|Avatar]]). Avatars have been popularized by online worlds like The Palace, [[Second Life]], Active Worlds, IMWU, Zepeto and others.

- Starring in media (Virtual actor). This form of media most commonly involves films or television series. These virtual actors can either be digital representations of real actors or entirely computer-generated characters.

## History

### Early models

Ergonomic analysis provided some of the earliest applications in computer graphics for modeling a human figure and its motion. William Fetter, a Boeing art director in early 20th Century, was the first person to draw a human figure using a computer. This figure is known as the "Boeing Man." The seven jointed "First Man", used for studying the instrument panel of a Boeing 747, enabled many pilot motions to be displayed by articulating the figure's pelvis, neck, shoulders, and elbows. The addition of twelve extra joints to "First Man" produced "Second Man". This figure was used to generate a set of animation film sequences based on a series of photographs produced by Eadweard Muybridge.

Then several models were developed by various companies*: Cyberman* (Cybernetic man-model) was developed by Chrysler Corporation for modeling human activity in and around a car. It is based on 15 joints; the position of the observer is predefined.  *Combiman* (Computerized biomechanical man-model) was specifically designed to test how easily a human can reach objects in a cockpit; it is defined using a 35 internal-link skeletal system. *Boeman* was designed in 1969 by Boeing Corporation. It is based on a 50th-percentile three-dimensional human model. He can reach for objects like baskets, collisions are detected, and visual interferences are identified. Boeman is built as a 23-joint figure with variable link lengths. *Sammie* (System for Aiding Man Machine Interaction Evaluation) was designed in 1972 at the University of Nottingham for general ergonometric design and analysis. This was a highly detailed parameterized human model and it presents a choice of physical types: slim, fat, muscled, etc. The vision system was very developed and complex objects have been manipulated by Sammie, based on 21 rigid links with 17 joints. Another interesting Virtual Human, *Buford* was developed at Rockwell International to find reach and clearance areas around a model positioned by the operator. The figure represented a 50th-percentile human model and was covered by CAD-generated polygons. Buford is composed of 15 independent links that must be redefined at each modification.

In facial modelling, Parke produced a representation of the head and face at the University of Utah, and three years later, he proposed parametric models to produce a more realistic face.

Some researchers have also used  elementary volumes to create virtual human models e.g. cylinders by Poter and Willmert or ellipsoids by Herbison-Evans. Badler and Smoliar proposed Bubbleman as a three-dimensional human figure consisting of a number of spheres or bubbles. The model was based on overlap of spheres, and  the intensity and size of the spheres varied depending on the distance from the observer.

In the early 1980s, Tom Calvert, a professor of kinesiology and computer science at Simon Fraser University, attached potentiometers to a body and used the output to drive computer-animated figures for choreographic studies and clinical assessment of movement abnormalities. Calvert's animation system used the motion capture apparatus together with Labanotation and kinematic specifications to fully specify character motion.

At the same time,  the Jack software package was developed at the Center for Human Modeling and Simulation at the University of Pennsylvania, and was made commercially available from Tecnomatix,  Jack provided a 3D interactive environment for controlling articulated figures. It featured a detailed human model and included realistic behavioral controls, anthropometric scaling, task animation and evaluation systems, view analysis, automatic reach and grasp, collision detection and avoidance, and many other useful tools for a wide range of applications. "

### Production of films and demos

In the beginning of the Eighties, several companies and research groups produced short films and demos involving Virtual Humans. In particular, [[Information International, Inc|Information International Inc]], commonly called Triple-I or III demonstrated the potential for computer graphics to do amazing things, by producing a 3D scan of Peter Fonda's head, and the ultimate demo, “[[Adam Powers, The Juggler|Adam Powers, the Juggler"]].

In 1982, Philippe Bergeron, Nadia Magnenat-Thalmann and Daniel Thalmann produced Dream Flight, a film depicting a person (articulated stick figure) transported over the Atlantic Ocean from Paris to New York. The film was completely programmed using the MIRA graphical language, an extension of the Pascal language based on graphical abstract data types. The film received several awards and was shown at the SIGGRAPH ‘83 Film Show. Another film became a breakthrough in 1985, the film "Tony de Peltrie" that used for the first time facial animation techniques to tell a story. During the same year, the Hard Woman video for the Mick Jagger's song was developed by [[Digital Productions]] that showed a nice animation of a stylized woman. At the same time, "The Making Of Brilliance" was created by Robert Abel & Associates as a TV commercial, and showed incredible motion and rendering for its time.

In 1987, the Engineering Institute of Canada celebrated its 100th anniversary. A major event, sponsored by Bell Canada and Northern Telecom, took place at the Place des Arts in Montreal. For this event, Nadia Magnenat-Thalmann and Daniel Thalmann simulated Marilyn Monroe and Humphrey Bogart meeting in a cafe in the old town  of Montreal. This film Rendez-vous in Montreal was the first film that has modelled 3D legendary stars. The film is a result of an extensive research on the 3D cloning aspect of real humans as well as the modelling of their behaviour.

In 1988 "Tin Toy" was the first film made by computer to obtain an Oscar (as Best Animated Short Film). It is the story of a tin one-man band toy, attempting to escape from Billy, a silly infant. The same year, deGraf/Wahrman developed "Mike the Talking Head" for Silicon Graphics to demonstrate the real-time capabilities of their new 4D machines. Mike was driven by a specially built controller that allowed a single puppeteer to handle many parameters of the character's face, including mouth, eyes, expression, and head position. The Silicon Graphics hardware provided real-time interpolation between facial expressions and head geometry as controlled by the performer. Mike was performed live in that year's SIGGRAPH film and video show.

In 1989, Kleiser-Walczak produced Dozo, a computer animation of a woman dancing in front of a microphone while singing a song for a music video. They captured the motion using an optically-based solution from Motion Analysis with multiple cameras to triangulate the images of small pieces of reflective tape placed on the body. The resulting output is the 3-D trajectory of each reflector in the space.

In 1989, in the film "The Abyss", a particular sequence shows a watery pseudopod acquiring a human face. This represented an important step for future synthetic characters as it was then possible to transform one shape to another human face. In 1989, Lotta Desire, actress of "The Little Death" and "Virtually Yours" demonstrated advanced facial animation and first computer-animated kiss. Then, "Terminator II" movie marked in 1991 a milestone in the animation of virtual humans mixed with real people and decors.

In the nineties, several short movies were produced, the most well-known is “Geri's Game” from Pixar which received the Academy Award for Animated Short films.

### More recent research

Behavioral animation was introduced and developed by Craig Reynolds. He had simulated flocks of birds alongside schools of fish for the purpose of studying group intuition and movement. By integrating numerous virtual humans to inhabit virtual worlds, Musse and Thalmann then initiated the field of [[Crowd simulation|crowd simulation]].

Starting in the nineties, researchers have shifted to real-time animation and to the interaction with virtual worlds. The merge of Virtual Reality, Human Animation and Video Analysis techniques has led to the integration of Virtual Humans in Virtual Reality, the interaction with these virtual humans, and the self-representation as a clone or avatar or participant in the [[Virtual world|Virtual World]]. Interaction with Virtual Environments was planned to be at various level of user configuration. A high-end configuration could involve an immersive environment where users would interact by voice, gesture and physiological signals with virtual humans that would help them explore their digital data environment, both locally and over the Web. For this, Virtual Humans started to be able to recognize gestures, speech and expressions of the user and answer by speech and animation. The ultimate objective of this development is to create  realistic and believable virtual humans with adaptation, perception and memory. These virtual humans paved the way of today research to produce virtual humans that can act freely while simulating emotions. Ideally, the goal is to have them aware of the environment and unpredictable.

## Applications

- Virtual people for simulation-based learning and training (transportation, civil engineering, etc.), skill development, team coordination, and decision-making.
- Virtual users for the ergonomic analysis in work environments and vehicles.
- [[Virtual newscaster|Virtual presenters]] for TV and the Web.
- Virtual individuals and crowds for the simulation and training in case of emergency situations.
- Virtual mannequins for the clothing industry.
- Virtual actors for movies.
- Virtual patients for orthopedic surgery, plastic surgery and prostheses and rehabilitation.
- Virtual people for the treatment of social anxiety disorder and phobia and virtual psychotherapies.
- Virtual inhabitants for virtual cities and architectural simulation with buildings, landscapes and lights, etc.
- [[Avatar (computing)|Virtual characters]] for [[PC game|computer games]] and Lunaparks/casinos.
- Virtual athletes for sport simulation and teaching.
- Virtual soldiers for military applications such as battlefield simulation, team training, and peace-keeping operations.
- Virtual characters for interactive drama
- Virtual workers for the simulation of human activity in industrial or other workplace environments.
- Virtual ancient people for inhabited cultural heritage sites.
- Virtual representations of participants in virtual conferences in order to reduce the transmission bandwidth requirements.
- Virtual employees for design and maintenance of equipment: design for access, ease of repair, safety, tool clearance, visibility, etc.
- Virtual people for human factor analysis.
- Virtual influencer - Studies show that human-like appearance of virtual humans show higher message credibility than anime-like virtual humans in advertising context.

## See also

-
-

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

- Virtual humans: thirty years of research, what next?: <http://dx.doi.org/10.1007/s00371-005-0363-6>
- MetaHuman | Realistic Person Creator: <https://www.unrealengine.com/en-US/metahuman>
- Artistry Tools | Unity: <https://unity.com/solutions/unity-weta-tools>
- Realtime Vulkan Hair, GitHub: <https://github.com/clach/Realtime-Vulkan-Hair>
- Compute Shader - Vulkan Tutorial: <https://vulkan-tutorial.com/Compute_Shader>
- Vulkan® 1.3.275 - A Specification (With all ratified extensions): <https://registry.khronos.org/vulkan/specs/1.3-khr-extensions/html/chap22.html>
- Animation Blueprints: <https://docs.unrealengine.com/5.2/en-US/animation-blueprints-in-unreal-engine/>
- Phase-Functioned Neural Networks for Character Control: <https://theorangeduck.com/page/phase-functioned-neural-networks-character-control>
- Data-Driven Physics for Human Soft Tissue Animation, ps.is.mpg.de: <https://ps.is.mpg.de/publications/meekyoung-siggraph>
- Behavioral Animation, www.red3d.com: <https://www.red3d.com/cwr/behave.html>
- GENEA Challenge 2022: Co-Speech Gesture Generation: <https://www.ea.com/technology/news/genea-challenge-2022>
- Quelles opportunités les influenceurs virtuels offrent-ils aux marques ?, UBA Belgium: <https://www.ubabelgium.be/fr/news-resources/item/2024/12/13/quelles-opportunites-les-influenceurs-virtuels-offrent-ils-aux-marques>

---
Text from Wikipedia, "Virtual human", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1367030348), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
