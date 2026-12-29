---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/api/checkpoint-get.md"
licence: "MIT"
trust: project docs
made: build.py
---

## Route URL

```none
GET https://playcanvas.com/api/checkpoints/:id
```

## Description

Get a checkpoint by its id.

## Example

```sh
curl -H "Authorization: Bearer {accessToken}" "https://playcanvas.com/api/checkpoints/{id}"
```

HTTP Request

```text
GET https://playcanvas.com/api/checkpoints/{id}
Authorization: Bearer {accessToken}
```

## Parameters

| Name | Type     | Required | Default | Description               |
| ---- | -------- | :------: | :-----: | ------------------------- |
| `id` | `string` | ✔️       | —       | The id of the checkpoint. |

## Response Schema

```none
Status: 200
```

```json
{
    "id": string,
    "user": {
        "id": int,
        "fullName": string,
        "username": string
    },
    "createdAt": date,
    "description": string
}
```

## Errors

| Code | Description          |
| ---- | -------------------- |
| 401  | Unauthorized         |
| 403  | Forbidden            |
| 404  | Checkpoint not found |
| 429  | Too many requests    |

## Rate Limiting

This route uses a [normal](/user-manual/api#rate-limiting) rate limit.
