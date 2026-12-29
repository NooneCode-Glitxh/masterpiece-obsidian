---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerInputPermissions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputPermissions Class

Contains APIs to enable/disable player input permissions.

## Methods
- [isPermissionCategoryEnabled](#ispermissioncategoryenabled)
- [setPermissionCategory](#setpermissioncategory)

### **isPermissionCategoryEnabled**
`
isPermissionCategoryEnabled(permissionCategory: InputPermissionCategory): boolean
`

Returns true if an input permission is enabled.

#### **Parameters**
- **permissionCategory**: [*InputPermissionCategory*](InputPermissionCategory.md)

**Returns** *boolean*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setPermissionCategory**
`
setPermissionCategory(permissionCategory: InputPermissionCategory, isEnabled: boolean): void
`

Enable or disable an input permission. When enabled the input will work, when disabled will not work.

#### **Parameters**
- **permissionCategory**: [*InputPermissionCategory*](InputPermissionCategory.md)
- **isEnabled**: *boolean*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
