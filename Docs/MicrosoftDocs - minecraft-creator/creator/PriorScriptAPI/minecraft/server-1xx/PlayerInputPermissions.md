---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerInputPermissions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputPermissions Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerInputPermissions.md).

Contains APIs to enable/disable player input permissions.

## Properties

### **cameraEnabled**
`cameraEnabled: boolean;`

Camera input permissions for the player. If set to true, input relating to camera movement is enabled for the player.

Type: *boolean*

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.

### **movementEnabled**
`movementEnabled: boolean;`

Movement input permissions for the player. If set to true input relating to movement is enabled for the player.

Type: *boolean*

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.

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
