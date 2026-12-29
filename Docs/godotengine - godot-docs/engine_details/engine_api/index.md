---
type: guide
from: "godotengine/godot-docs"
source: "https://github.com/godotengine/godot-docs/blob/HEAD/engine_details/engine_api/index.rst"
licence: "CC BY 3.0"
trust: project docs
made: build.py
---
:allow_comments: False


# Engine extension APIs
This section introduces various ways in which you can extend the engine with C++ code.
You can use these APIs by creating a `module`.
Note that you can change the engine in many more ways than presented here — this section just presents
a subselection of common and useful ways to do it.

Alternatively, some of the functions presented here are also available through the
`GDExtension` API.
You can use them in C++ by creating a `godot-cpp` based GDExtension,
or with any of the `community-created GDExtension implementations`. Note though
that some aspects of the code or directory structures may be different in GDExtension compared to the module APIs.

.. toctree::
   :maxdepth: 1
   :name: toc-devel-cpp-source-advanced

   custom_modules_in_cpp
   vendor_runtime_module
   gdextension/index
   binding_to_external_libraries
   custom_resource_format_loaders
   custom_audiostreams
   custom_platform_ports
