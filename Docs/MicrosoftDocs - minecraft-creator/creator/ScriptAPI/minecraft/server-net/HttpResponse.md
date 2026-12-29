---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/HttpResponse.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# HttpResponse Class

Main object that contains result information from a request.

## Properties

### **body**
`read-only body: string;`

Body content of the HTTP response.

Type: *string*

### **headers**
`read-only headers: HttpHeader[];`

A collection of HTTP response headers returned from the request.

Type: [*HttpHeader*](HttpHeader.md)[]

### **request**
`read-only request: HttpRequest;`

Information that was used to formulate the HTTP response that this object represents.

Type: [*HttpRequest*](HttpRequest.md)

### **status**
`read-only status: number;`

HTTP response code for the request. For example, 404 represents resource not found, and 500 represents an internal server error.

Type: *number*

## Methods
- [deserialize](#deserialize)

### **deserialize**
`
deserialize(identifier: string): minecraftserver.ISerializable
`

#### **Parameters**
- **identifier**: *string*

**Returns** [*@minecraft/server.ISerializable*](../../../scriptapi/minecraft/server/ISerializable.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*SerializableParseError*](SerializableParseError.md)
