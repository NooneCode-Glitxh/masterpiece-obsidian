---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/HttpHeader.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# HttpHeader Class

Represents an HTTP header - a key/value pair of meta-information about a request.

## Properties

### **key**
`key: string;`

Key of the HTTP header.

Type: *string*

Notes:
  - This property can be edited in early-execution mode.

### **value**
`value: minecraftserveradmin.SecretString | string;`

Value of the HTTP header.

Type: [*@minecraft/server-admin.SecretString*](../../../scriptapi/minecraft/server-admin/SecretString.md) | *string*

Notes:
  - This property can be edited in early-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new HttpHeader(key: string, value: minecraftserveradmin.SecretString | string)
`

#### **Parameters**
- **key**: *string*
- **value**: [*@minecraft/server-admin.SecretString*](../../../scriptapi/minecraft/server-admin/SecretString.md) | *string*

**Returns** [*HttpHeader*](HttpHeader.md)

#### Examples

##### ***simpleHttpRequest.ts***

```typescript
import { HttpRequest, HttpHeader, HttpRequestMethod, http } from '@minecraft/server-net';

async function updateScore() {
  const req = new HttpRequest('http://localhost:3000/updateScore');

  req.body = JSON.stringify({
    score: 22,
  });

  req.method = HttpRequestMethod.Post;
  req.headers = [new HttpHeader('Content-Type', 'application/json'), new HttpHeader('auth', 'my-auth-token')];

  await http.request(req);
}
```

(preview) Work with this sample on the [MCTools.dev](https://mctools.dev/?open=gp/simpleHttpRequest.ts) code sandbox.
