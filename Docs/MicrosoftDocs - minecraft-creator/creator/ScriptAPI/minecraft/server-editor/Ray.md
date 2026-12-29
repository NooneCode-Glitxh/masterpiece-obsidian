---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/Ray.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Ray Type Alias

Ray representing a direction from a set location. This location typically corresponds to the location of a mouse click performed on the client.

## Declaration
`export type Ray = {
    location: minecraftserver.Vector3;
    direction: minecraftserver.Vector3;
    cursorBlockLocation: minecraftserver.Vector3;
    rayHit: boolean;
};`
