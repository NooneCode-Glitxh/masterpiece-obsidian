---
type: guide
from: "OpenMW/openmw"
source: "https://github.com/OpenMW/openmw/blob/HEAD/docs/source/reference/lua-scripting/tables/packages.rst"
licence: "GPL 3.0"
trust: project docs
made: build.py
---
.. list-table::
   :widths: 30 40 60
   :header-rows: 1

   * - Package
     - Context
     - Description
   * - `ambient`
     - |bdg-ctx-menu| |bdg-ctx-player|
     - Controls background sounds for given player.
   * - `animation`
     - |bdg-ctx-local|
     - Animation controls.
   * - `async`
     - |bdg-ctx-all|
     - Timers and callbacks.
   * - `camera`
     - |bdg-ctx-player|
     - Controls camera.
   * - `content`
     - |bdg-ctx-load|
     - Content manipulation.
   * - `core`
     - |bdg-ctx-all|
     - Functions that are common for both global and local scripts
   * - `debug`
     - |bdg-ctx-player|
     - Collection of debug utils.
   * - `input`
     - |bdg-ctx-menu| |bdg-ctx-player|
     - User input.
   * - `interfaces`
     - |bdg-ctx-all|
     - Public interfaces of other scripts.
   * - `markup`
     - |bdg-ctx-all|
     - API to work with markup languages.
   * - `menu`
     - |bdg-ctx-menu|
     - Main menu functionality, such as managing game saves
   * - `nearby`
     - |bdg-ctx-local|
     - Read-only access to the nearest area of the game world.
   * - `postprocessing`
     - |bdg-ctx-player|
     - Controls post-process shaders.
   * - `self`
     - |bdg-ctx-local|
     - Full access to the object the script is attached to.
   * - `storage`
     - |bdg-ctx-all|
     - Storage API. In particular can be used to store data between game sessions.
   * - `types`
     - |bdg-ctx-global| |bdg-ctx-local| |bdg-ctx-player|
     - Functions for specific types of game objects.
   * - `ui`
     - |bdg-ctx-menu| |bdg-ctx-player|
     - Controls `user interface`.
   * - `util`
     - |bdg-ctx-all|
     - Defines utility functions and classes like 3D vectors, that don't depend on the game world.
   * - `vfs`
     - |bdg-ctx-all|
     - Read-only access to data directories via VFS.
   * - `world`
     - |bdg-ctx-global|
     - Read-write access to the game world.
