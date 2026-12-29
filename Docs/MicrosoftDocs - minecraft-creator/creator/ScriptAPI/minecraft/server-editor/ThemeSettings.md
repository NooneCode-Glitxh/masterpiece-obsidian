---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ThemeSettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ThemeSettings Class

## Methods
- [addNewTheme](#addnewtheme)
- [canThemeBeModified](#canthemebemodified)
- [deleteTheme](#deletetheme)
- [getCurrentTheme](#getcurrenttheme)
- [getThemeColors](#getthemecolors)
- [getThemeIdList](#getthemeidlist)
- [getThemeName](#getthemename)
- [resolveColorKey](#resolvecolorkey)
- [setCurrentTheme](#setcurrenttheme)
- [setThemeName](#setthemename)
- [updateThemeColor](#updatethemecolor)

### **addNewTheme**
`
addNewTheme(id: string, name?: string, sourceThemeId?: string): void
`

#### **Parameters**
- **id**: *string*
- **name**?: *string* = `null`
- **sourceThemeId**?: *string* = `null`
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **canThemeBeModified**
`
canThemeBeModified(id: string): boolean
`

#### **Parameters**
- **id**: *string*

**Returns** *boolean*

### **deleteTheme**
`
deleteTheme(id: string): void
`

#### **Parameters**
- **id**: *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **getCurrentTheme**
`
getCurrentTheme(): string
`

**Returns** *string*

### **getThemeColors**
`
getThemeColors(id: string): Record<string, minecraftserver.RGBA> | undefined
`

#### **Parameters**
- **id**: *string*

**Returns** Record<*string*, [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)> | *undefined*

### **getThemeIdList**
`
getThemeIdList(): string[]
`

**Returns** *string*[]

### **getThemeName**
`
getThemeName(id: string): string
`

#### **Parameters**
- **id**: *string*

**Returns** *string*
  
Notes:
- This function can throw errors.

### **resolveColorKey**
`
resolveColorKey(key: ThemeSettingsColorKey): minecraftserver.RGBA
`

#### **Parameters**
- **key**: [*ThemeSettingsColorKey*](ThemeSettingsColorKey.md)

**Returns** [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)

### **setCurrentTheme**
`
setCurrentTheme(id: string): void
`

#### **Parameters**
- **id**: *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setThemeName**
`
setThemeName(id: string, name: string): void
`

#### **Parameters**
- **id**: *string*
- **name**: *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **updateThemeColor**
`
updateThemeColor(id: string, key: ThemeSettingsColorKey, newColor: minecraftserver.RGBA): void
`

#### **Parameters**
- **id**: *string*
- **key**: [*ThemeSettingsColorKey*](ThemeSettingsColorKey.md)
- **newColor**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
