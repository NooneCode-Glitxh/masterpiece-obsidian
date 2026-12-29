---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/gems/reference/aws/aws-gamelift/session-management/integration.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

## Integrate game client

For a client application, your game must implement the following use cases to manage a session:
- `CreateSession`
- `SearchSessions`
- `JoinSession`
- `LeaveSession`

The AWS GameLift Gem provides both [C++ APIs](cpp-api/) and [scripting](scripting/). You can implement these use cases using either method.


## Integrate dedicated server

To establish communication between your server and GameLift, you must notify GameLift that your server is ready, and then have your server respond to GameLift notifications.

For more details on GameLift server initialization, refer to the [Server initialization](cpp-api/#server-initialization) section of the AWS GameLift Gem C++ API page.

For more details on GameLift server notifications, refer to the [Server notifications](cpp-api/#server-notifications) section of the AWS GameLift Gem C++ API page.


## Related information

- [Integrating Games with Custom Game Servers](https://docs.aws.amazon.com/gamelift/latest/developerguide/integration-custom-intro.html)
