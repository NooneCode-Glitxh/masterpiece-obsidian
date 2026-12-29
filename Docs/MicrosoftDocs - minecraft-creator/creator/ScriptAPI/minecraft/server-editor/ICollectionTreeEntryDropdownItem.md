---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ICollectionTreeEntryDropdownItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ICollectionTreeEntryDropdownItem Interface

## Extends
- *ICollectionTreeEntryItem*

## Properties

### **value**
`read-only value: string;`

Value of the entry item.

Type: *string*

## Methods
- [updateMenuOptions](#updatemenuoptions)

### **updateMenuOptions**
`
updateMenuOptions(menuOptions: ICollectionTreeEntryDropdownItemMenuOption[], newValue?: string): void
`

Update list of dropdown menu options.

#### **Parameters**
- **menuOptions**: *ICollectionTreeEntryDropdownItemMenuOption*[]
  
  New list of updated menu options
- **newValue**?: *string*
  
  New value value to use for the dropdown

**Returns** *void*
