---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IProgressIndicatorPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IProgressIndicatorPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for progress indicator property item

## Properties

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. If undefined, the label will be visible by default.

Type: *boolean*

### **progress**
`progress?: IObservableProp<number>;`

Normalized loading progress (0 to 1).

Type: *IObservableProp<number>*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: LocalizedString;`

Tooltip description of the property item.

Type: *LocalizedString*

### **variant**
`variant?: ProgressIndicatorPropertyItemVariant;`

Determines how we display progress indicator. If undefined, it will default to Spinner.

Type: *ProgressIndicatorPropertyItemVariant*
