---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IDataTablePropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IDataTablePropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports data entries displayed in a table

## Methods
- [updateEntries](#updateentries)
- [updateEntry](#updateentry)
- [updateRow](#updaterow)

### **updateEntries**
`
updateEntries(data: IDataTablePropertyItemEntry[][]): void
`

Update table entries

#### **Parameters**
- **data**: *IDataTablePropertyItemEntry*[][]
  
  New data entries.

**Returns** *void*

### **updateEntry**
`
updateEntry(data: IDataTablePropertyItemEntry, row: number, column: number): void
`

Update table cell entry

#### **Parameters**
- **data**: *IDataTablePropertyItemEntry*
  
  New data entry.
- **row**: *number*
  
  Cell row index.
- **column**: *number*
  
  Cell column index.

**Returns** *void*

### **updateRow**
`
updateRow(data: IDataTablePropertyItemEntry[], row: number): void
`

Update table row entries

#### **Parameters**
- **data**: *IDataTablePropertyItemEntry*[]
  
  New data entries.
- **row**: *number*
  
  Cell row index.

**Returns** *void*
