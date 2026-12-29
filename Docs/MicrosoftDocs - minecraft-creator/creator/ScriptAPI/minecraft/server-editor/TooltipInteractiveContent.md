---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/TooltipInteractiveContent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TooltipInteractiveContent Type Alias

Content properties to display interactive tooltips

## Declaration
`export type TooltipInteractiveContent = {
    title?: LocalizedString;
    description?: (TooltipInteractiveContentDescriptionItem | TooltipInteractiveContentDescriptionItem[])[];
};`
