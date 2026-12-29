---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/economy-monetization/economy-v2/catalog/etags.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ETags

[!INCLUDE [notice](../../../includes/_economy-release.md)]

This guide will go through using ETags to manage item updates.

## What are ETags?

ETags are a concurrency management option for managing items and their updates.

An `ETag` will be returned with the success response when creating or updating a draft item.

### `UpdateDraftItem` Request

```json
{
  "Item": {
    "Id": "e08acd29-f28a-4cbb-b8d6-7df74c7f0e4a",
    "Type": "ugc",
    "AlternateIds": [],
    "Title": {
        "NEUTRAL": "ETag Test"
    }
  }
}
```

### `UpdateDraftItem` Response

```json
{
    "code": 200,
    "status": "OK",
    "data": {
        "Item": {
            "Id": "e08acd29-f28a-4cbb-b8d6-7df74c7f0e4a",
            "Type": "ugc",
            "Title": {
                "NEUTRAL": "ETag Test"
            },
            ...
            "ETag": "\"7800e585-0000-0300-0000-623364bf0000\""
        }
    }
}
```

This `ETag` will be returned from any of the APIs that return the **draft item** (such as `GetDraftItem`, `GetEntityDraftItems`, and `GetDraftItems`). This `ETag` will also be updated every time an update is made with `UpdateDraftItem`

## Using ETags

ETags can be passed in as an **optional** parameter to `UpdateDraftItem` and `PublishDraftItem` calls. If passed in, a check will be done between the draft item's `ETag` and the passed in parameter. If the two ETags don't match, the request will be rejected.

### `Publish Item` Request

```json
{
  "Id": "e08acd29-f28a-4cbb-b8d6-7df74c7f0e4a",
  "ETag": "\"7800e585-0000-0300-0000-623364bf0000\""
}
```

The above request would publish the item successfully. Providing any other `ETag` value would throw an error and reject the request.

ETags are useful where you're expecting multiple users or sources to be simultaneously modifying an item. They allow you to ensure that no data is overridden by another update.
