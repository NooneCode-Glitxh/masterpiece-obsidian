---
type: guide
from: "googleforgames/agones"
source: "https://github.com/googleforgames/agones/blob/HEAD/site/content/en/docs/Integration Patterns/allocation-from-fleet.md"
licence: "Apache 2.0"
trust: project docs
made: build.py
---


![Allocated Lifecycle Sequence Diagram](../../../diagrams/gameserver-lifecycle.puml.png)

## Sample `GameServerAllocation`

Since Agones will automatically add the label `agones.dev/fleet` to a `GameServer` of a given `Fleet`, we can use that 
label selector to target a specific `Fleet` by name. In this instance, we are targeting the `Fleet` `xonotic`.

```yaml
apiVersion: "allocation.agones.dev/v1"
kind: GameServerAllocation
spec:
  selectors:
    - matchLabels:
        agones.dev/fleet: xonotic
```

## Next Steps:

- Read the various specification references.
  - Review the [GameServer]({{< ref "/docs/Reference/gameserver.md" >}}) spec.
  - Review the [Fleet]({{< ref "/docs/Reference/fleet.md" >}}) spec.
  - Review the [GameServerAllocation]({{< ref "/docs/Reference/gameserverallocation.md" >}}) spec.
- Review the specifics of [Health Checking]({{< ref "/docs/Guides/health-checking.md" >}}).
- See all the commands the [Client SDK]({{< ref "/docs/Guides/Client SDKs/_index.md" >}}) provides - we only show a few here!
- Check out the [Allocator Service]({{< ref "/docs/Advanced/allocator-service.md" >}}) as a richer alternative to `GameServerAllocation`.
- If you aren't familiar with the term [Pod](https://kubernetes.io/docs/concepts/workloads/pods/pod/), this should provide a reference.
