---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IMinimapPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IMinimapPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Minimap property item

## Properties

### **alignment**
`alignment?: LayoutAlignment;`

Alignment of the map in the container. If not defined, LayoutAlignment.Center is used.

Type: *LayoutAlignment*

### **clickable**
`clickable?: boolean;`

Whether the minimap is clickable. If undefined, defaults to true.

Type: *boolean*

### **customMarkerIcons**
`customMarkerIcons?: Record<string, string>;`

Custom marker icon registration. Maps the iconIdentifier (used when adding custom markers via addCustomMarker) to image resource paths for UI rendering. Only needed for Custom marker type. Multiplayer and Location use built-in icons.

Type: *Record<string, string>*

### **isMeMarkerShown**
`isMeMarkerShown?: boolean;`

Whether to show me marker on the minimap. If undefined, defaults to true.

Type: *boolean*

### **mapImageSize**
`mapImageSize?: number | {
        width: number;
        height: number;
    };`

Size of the map image. If undefined, defaults to 35.

Type: *number* | *{
        width: number;
        height: number;
    }*

### **onClick**
`onClick?: (arg0: number, arg1: number, arg2: number) => void;`

Called when the minimap is clicked.

Type: (arg0: *number*, arg1: *number*, arg2: *number*) => *void*

### **visibleMarkerTypes**
`visibleMarkerTypes?: MinimapMarkerType[];`

Per-type marker visibility. If omitted, no marker types are shown. Only controls presentation. Markers must be added via C++ API to exist.

Type: *MinimapMarkerType*[]
