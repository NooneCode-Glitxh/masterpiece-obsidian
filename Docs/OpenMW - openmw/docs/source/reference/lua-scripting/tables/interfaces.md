---
type: guide
from: "OpenMW/openmw"
source: "https://github.com/OpenMW/openmw/blob/HEAD/docs/source/reference/lua-scripting/tables/interfaces.rst"
licence: "GPL 3.0"
trust: project docs
made: build.py
---
.. list-table::
  :widths: 30 40 60
  :header-rows: 1

  * - Interface
    - Context
    - Description
  * - `Activation`
    - |bdg-ctx-global|
    - Allows to extend or override built-in activation mechanics.
  * - `AI`
    - |bdg-ctx-local|
    - Control basic AI of NPCs and creatures.
  * - `AnimationController`
    - |bdg-ctx-local|
    - Control animations of NPCs and creatures.
  * - `Camera`
    - |bdg-ctx-player|
    - Allows to alter behavior of the built-in camera script without overriding the script completely.
  * - `Controls`
    - |bdg-ctx-player|
    - Allows to alter behavior of the built-in script that handles player controls.
  * - `Crimes`
    - |bdg-ctx-global|
    - Commit crimes.
  * - `Combat`
    - |bdg-ctx-local| |bdg-ctx-global|
    - Control combat of NPCs and creatures
  * - `Drowning`
    - |bdg-ctx-local|
    - Allows to alter or override the drowning damage applied to NPCs and the player.
  * - `GamepadControls`
    - |bdg-ctx-player|
    - Allows to alter behavior of the built-in script that handles player gamepad controls.
  * - `ItemUsage`
    - |bdg-ctx-global|
    - Allows to extend or override built-in item usage mechanics.
  * - `MWUI`
    - |bdg-ctx-menu| |bdg-ctx-player|
    - Morrowind-style UI templates.
  * - `Projectiles`
    - |bdg-ctx-global|
    - Allows altering projectile behaviour.
  * - `Settings`
    - |bdg-ctx-global| |bdg-ctx-menu| |bdg-ctx-player| 
    - Save, display and track changes of setting values.
  * - `SkillProgression`
    - |bdg-ctx-player|
    - Control, extend, and override skill progression of the player.
  * - `SpellCasting`
    - |bdg-ctx-local|
    - Allows to control, extend, and override spell casting
  * - `UI`
    - |bdg-ctx-player|
    - High-level UI modes interface. Allows to override parts of the interface.
