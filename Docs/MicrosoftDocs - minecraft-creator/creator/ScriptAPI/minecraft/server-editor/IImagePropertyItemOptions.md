---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IImagePropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IImagePropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Image property item

## Properties

### **alignment**
`alignment?: LayoutAlignment;`

Alignment of the image in the container. If not defined, LayoutAlignment.Start is used.

Type: *LayoutAlignment*

### **imageSize**
`imageSize?: number | {
        width: number;
        height: number;
    };`

Size of the image. If undefined, defaults to 10.

Type: *number* | *{
        width: number;
        height: number;
    }*

### **onClick**
`onClick?: (arg0: number, arg1: number) => void;`

Called when image is clicked.

Type: (arg0: *number*, arg1: *number*) => *void*
