---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/live-service-management/service-gateway/automation/cloudscript/index.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# CloudScript

CloudScript is one of PlayFab's most versatile features. It allows client code to request execution of any custom server-side functionality you can implement, and it can be used in conjunction with virtually *anything*.

CloudScript enables you to build server-side logic and functionality that scales to meet your demand, without worrying about servers or infrastructure. You can create CloudScript functions that can only be accessed via your service, to prevent any tampering attempts from clients.

For example, you can have a client request a "daily reward" from your game, and trust your server-side validation to prevent granting the reward twice.

## See Also

To leverage the power of [CloudScript using Azure Functions](../cloudscript-af/index.md), check out our [CloudScript using Azure Functions quickstart guide](../cloudscript-af/quickstart.md).
