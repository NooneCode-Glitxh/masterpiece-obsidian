---
type: guide
from: "godotengine/godot-docs"
source: "https://github.com/godotengine/godot-docs/blob/HEAD/tutorials/ui/index.rst"
licence: "CC BY 3.0"
trust: project docs
made: build.py
---
:allow_comments: False


# User interface (UI)
In this section of the tutorial, we explain the basics of creating a graphical
user interface (GUI) in Godot.

## UI building blocks
Like everything else in Godot, the user interface is built using nodes, specifically
`Control` nodes. There are many different types of controls
which are useful for creating specific types of GUIs. For simplicity, we can
separate them into two groups: content and layout.

Typical content controls include:

* `Buttons`
* `Labels`
* `LineEdits` and `TextEdits`

Typical layout controls include:

* `BoxContainers`
* `MarginContainers`
* `ScrollContainers`
* `TabContainers`
* `Popups`

The following pages explain the basics of using such controls.

.. toctree::
   :maxdepth: 1
   :name: toc-gui-basics

   size_and_anchors
   gui_containers
   custom_gui_controls
   gui_navigation
   control_node_gallery

## GUI skinning and themes
Godot features an in-depth skinning/theming system for control nodes. The pages in this section
explain the benefits of that system and how to set it up in your projects.

.. toctree::
   :maxdepth: 1
   :name: toc-gui-skinning

   gui_skinning
   gui_using_theme_editor
   gui_theme_type_variations
   gui_using_fonts

## Control node tutorials
The following articles cover specific details of using particular control nodes.

.. toctree::
   :maxdepth: 1
   :name: toc-control-nodes-tutorials

   bbcode_in_richtextlabel

## Creating applications
Godot can also be used to create applications (rather than games).

.. toctree::
   :maxdepth: 1
   :name: toc-applications

   creating_applications
