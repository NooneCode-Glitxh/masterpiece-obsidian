---
type: guide
from: "godotengine/godot-docs"
source: "https://github.com/godotengine/godot-docs/blob/HEAD/tutorials/assets_pipeline/importing_3d_scenes/index.rst"
licence: "CC BY 3.0"
trust: project docs
made: build.py
---
:allow_comments: False


# Importing 3D scenes
Godot supports importing 3D scenes from various file formats.
This documentation section describes what those formats are, and how to use
them, including exporting with the correct conventions and best practices,
and how to customize the node type using a suffix in the node name.
The import configuration article describes how to customize the
imported data using the import dock, the advanced import settings
dialog, and inherited scenes.

.. toctree::
   :maxdepth: 1
   :name: toc-learn-workflow-assets-importing_3d_scenes

   available_formats
   model_export_considerations
   node_type_customization
   import_configuration
   advanced_import_settings

.. seealso::

    3D scenes can be loaded at runtime using
    `runtime file loading and saving`,
    including from an exported project.
