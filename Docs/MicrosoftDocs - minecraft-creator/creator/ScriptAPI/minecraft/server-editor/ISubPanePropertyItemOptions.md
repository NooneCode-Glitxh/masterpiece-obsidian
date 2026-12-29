---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ISubPanePropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ISubPanePropertyItemOptions Interface

## Extends
- *IPropertyPaneOptions*

Optional properties for Sub Pane property item

## Properties

### **alignment**
`alignment?: LayoutAlignment;`

Alignment of property items within the pane of the property pane. If undefined, it will default to Left.

Type: *LayoutAlignment*

### **collapsed**
`collapsed?: boolean;`

Initial expander state of sub pane. If undefined, it will default to false.

Type: *boolean*

### **hasExpander**
`hasExpander?: boolean;`

Determines if sub pane should have an expander. If undefined, it will default to true.

Type: *boolean*

### **hasMargins**
`hasMargins?: boolean;`

Adds additional margins to sub pane. If undefined, it will default to true.

Type: *boolean*

### **height**
`height?: number | LayoutSize | LayoutFlex;`

Custom height of the property item. Use LayoutFlex.Grow to fill available vertical space.

Type: *number* | *LayoutSize* | *LayoutFlex*

### **icon**
`icon?: string;`

Pane icon shown in front of the pane header

Type: *string*

### **layout**
`layout?: PaneLayoutType;`

Determines layout of sub pane property items. If undefined, it will default to Vertical.

Type: *PaneLayoutType*

### **maxHeight**
`maxHeight?: number;`

Maximum height of the property item.

Type: *number*

### **scrollable**
`scrollable?: boolean;`

Enables scrolling for the pane if it has a max height defined.

Type: *boolean*

### **tags**
`tags?: string[];`

Tags associated with the sub pane, used by a parent sub pane view control's tag filter.

Type: *string*[]

### **width**
`width?: number | LayoutSize;`

Custom width of the property item.

Type: *number* | *LayoutSize*
