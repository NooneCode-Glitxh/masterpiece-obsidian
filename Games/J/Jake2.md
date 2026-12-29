---
type: game
genre:
  - "[[First-person shooter|first-person shooter]]"
  - "science fiction video game"
developer:
  - "Bytonic Software"
platform:
  - "Microsoft Windows"
complete: 50
words: 386
sources: 14
source: "https://en.wikipedia.org/w/index.php?oldid=1388556978"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Jake2"
---

# Jake2

**Jake2** is a Java port of the GPL release of the [[Quake II]] game engine.

## History

The 0.9.1 version of Jake2 was shown by the JOGL team for JavaOne 2004, to present an example of Java-OpenGL interoperability. Jake2 has since been used by Sun as an example of Java Web Start capabilities for games distribution over the internet.

As of August 2012, development is still active in the LWJake2 fork, which removed JOGL/JOAL in favor of LWJGL.

As of October 2012, a fork using the current version of Java OpenGL and Java OpenAL

has been made available on a git repository.

The game can be played online, launched as an Applet or Webstart. The new enhancements allows Jake2 to be run on mobile platforms as well, due to utilizing Jogl's OpenGL fixed function emulation via OpenGL ES2, or directly via OpenGL ES1. Joal enhancements further allows audio output on mobile devices. The fork has been updated in June 2013 for the latest Jogl release.

Last update to Jake2 by the original authors - Bytonic software - was on Jan 2015.

Since 2019 Jake2 was forked, updated to the modern java and libraries versions and being actively developed.

## Alternative uses

Possibly because its code is based on Java and thus is easy to modify, jake2 has been used for several experiments:
- In 2006, it was used to experiment playing 3D games with eye tracking. Survey data suggested that the mouse was indeed easier to use.
- In the beginning of 2009, people from the University of Beira Interior were able to reengineer Jake2 to work on GridGain, a grid implementation of MapReduce dual licensed under GPLv3 and proprietary licenses.
- In 2010, the port was converted to HTML5 by a group of Google engineers to showcase the abilities of Google Web Toolkit.

## Architecture

Jake2 is a full-Java application. It can use Java OpenGL / Java OpenAL or LWJGL for its internal Java low-level OpenGL library. Both single and multiplayer modes of Quake II are working, and it is possible to use it both as an installed application or by Java Web Start.

The performance of Jake2 is on par with the original C version. In some hardware configurations, it is even better.

## See also

- Java OpenGL
- Lightweight Java Game Library

## Where the facts come from

- Jake2, Jake2 development Team: <https://bytonic.de/html/jake2.html>
- Jake2 at JavaOne and WWDC, Jake2 development Team: <https://sourceforge.net/forum/forum.php?forum_id=387272>
- 3D Application and Game Development With OpenGL: <https://jogl.dev.java.net/ts1361.pdf>
- 3D Jake2 – Playtest, hexus.net: <http://www.hexus.net/content/item.php?item=3999>
- JDK 6u10: Jake2: Quake II in Java, Sun Microsystems: <http://java.sun.com/javase/6/webnotes/6u10/plugin2/jnlp/index.html#EXAMPLES_JAKE2>
- Jake2 on GitHub, GitHub: <https://github.com/demoth/jake2>
- Play with your eyes, Joystiq: <https://www.engadget.com/2006-08-03-play-with-your-eyes.html>
- Use of Eye Movements for Video Game Control, Queens University at Kingston: <http://research.cs.queensu.ca/~smith/papers/ace2006.pdf>
- Proceedings of the 2006 ACM SIGCHI international conference on Advances in computer entertainment technology, Association for Computing Machinery: <http://portal.acm.org/citation.cfm?id=1178847#citedby>
- Re-engineering Jake2 to work on a grid: <http://www.av.it.pt/conftele2009/Papers/96.pdf>
- GridGain product overview: <http://www.gridgain.com/product.html>
- Quake II GWT Port: <https://code.google.com/p/quake2-gwt-port>

---
Text from Wikipedia, "Jake2", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388556978), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
