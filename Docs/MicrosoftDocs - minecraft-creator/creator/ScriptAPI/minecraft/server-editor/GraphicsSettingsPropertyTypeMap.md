---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/GraphicsSettingsPropertyTypeMap.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# GraphicsSettingsPropertyTypeMap Type Alias

Defines type information for graphics settings properties.

## Declaration
`export type GraphicsSettingsPropertyTypeMap = {
    [GraphicsSettingsProperty.GraphicsMode]?: minecraftserver.GraphicsMode;
    [GraphicsSettingsProperty.ShowInvisibleBlocks]?: boolean;
    [GraphicsSettingsProperty.ShowChunkBoundaries]?: boolean;
    [GraphicsSettingsProperty.ShowCompass]?: boolean;
    [GraphicsSettingsProperty.NightVision]?: boolean;
    [GraphicsSettingsProperty.ShowToastNotifications]?: boolean;
    [GraphicsSettingsProperty.DisableEntityRendering]?: boolean;
    [GraphicsSettingsProperty.DisableTerrainRendering]?: boolean;
    [GraphicsSettingsProperty.DisableWeatherRendering]?: boolean;
    [GraphicsSettingsProperty.DisableParticleRendering]?: boolean;
    [GraphicsSettingsProperty.DisableBlockEntityRendering]?: boolean;
    [GraphicsSettingsProperty.DisableCloudRendering]?: boolean;
    [GraphicsSettingsProperty.ShowChat]?: boolean;
};`
