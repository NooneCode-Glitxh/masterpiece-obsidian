---
type: guide
from: "SpongePowered/SpongeDocs"
source: "https://github.com/SpongePowered/SpongeDocs/blob/HEAD/source/plugin/text/index.rst"
licence: "CC BY-SA 4.0"
trust: project docs
made: build.py
---
====
# Text
The Text API is used to create formatted text, which can be sent to players in chat messages and be used in
places such as in books and on signs.

Sponge uses the `Adventure`_ library as its text implementation.
Since Adventure already provides docs on how to create and manipulate text objects,
we will supply you with Sponge-specific guides and a basic introduction.

Pagination, the process of splitting content (such as lists of Text) into discrete pages, will also be discussed in
this section.

# Contents
.. toctree::
	:maxdepth: 2
	:titlesonly:

	Adventure Docs (external) <https://docs.papermc.io/adventure/>
	text
	representations/index
	pagination

.. _Adventure: https://docs.papermc.io/adventure/
