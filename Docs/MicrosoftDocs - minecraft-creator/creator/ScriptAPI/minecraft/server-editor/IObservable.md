---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IObservable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IObservable Interface

Represents a stateful value that can be observed by different objects.

## Properties

### **validator**
`read-only validator?: ObservableValidator<T>;`

Optional validator that will pre-process the new value.

Type: *ObservableValidator<T>*

### **value**
`read-only value: Readonly<T>;`

Current value of the observable.

Type: *Readonly<T>*

## Methods
- [set](#set)

### **set**
`
set(newValue: T): boolean
`

Updates the value and notifies dependent objects.

#### **Parameters**
- **newValue**: *T*
  
  New value to be set (will be processed by the validator if it exists).

**Returns** *boolean*
