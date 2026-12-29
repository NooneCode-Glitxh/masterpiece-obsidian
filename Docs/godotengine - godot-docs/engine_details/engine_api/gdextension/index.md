---
type: guide
from: "godotengine/godot-docs"
source: "https://github.com/godotengine/godot-docs/blob/HEAD/engine_details/engine_api/gdextension/index.rst"
licence: "CC BY 3.0"
trust: project docs
made: build.py
---
:allow_comments: False


# The GDExtension system
**GDExtension** is a Godot-specific technology that lets the engine interact with
native `shared libraries <https://en.wikipedia.org/wiki/Shared_library>`__
at runtime. You can use it to run native code without compiling it with the engine.

.. note:: GDExtension is *not* a scripting language and has no relation to
          `GDScript`.

This section describes how GDExtension works, and is generally aimed at people wanting to make a GDExtension from
scratch, for example to create language bindings. If you want to use existing language bindings, please refer to other
articles instead, such as the articles about `C++ (godot-cpp)` or one of the
`community-made ones`.

.. toctree::
   :maxdepth: 1
   :name: toc-tutorials-gdextension

   what_is_gdextension
   gdextension_file
   gdextension_interface_json_file
   gdextension_c_example
