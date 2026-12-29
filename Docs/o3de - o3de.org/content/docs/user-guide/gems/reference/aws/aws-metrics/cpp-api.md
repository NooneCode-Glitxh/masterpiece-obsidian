---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/gems/reference/aws/aws-metrics/cpp-api.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The AWS Metrics Gem provides a C++ API for submitting metrics and handling notifications using the O3DE EBus. For more information about using the EBus system, refer to the [EBus](/docs/user-guide/programming/messaging/ebus) documentation.

## Using the AWSMetricsRequestBus

Sample code for calling the APIs in C++.

```cpp
// Submit a metrics event and buffer it for sending in batch.
bool result = false;
AWSMetricsRequestBus::BroadcastResult(result, &AWSMetricsRequests::SubmitMetrics, metricsAttributes, 0, "C++", true);
 
// Or, submit a metrics event directly without using a buffer.
bool result = false;
AWSMetricsRequestBus::BroadcastResult(result, &AWSMetricsRequests::SubmitMetrics, metricsAttributes, 0, "C++", false);
 
// Flush all the buffered metrics events.
AWSMetricsRequestBus::Broadcast(&AWSMetricsRequests::FlushMetrics);
```

## Using the AWSMetricsNotificationBus

Use standard EBus notification handlers for capturing OnSendMetricsSuccess and OnSendMetricsFailure notifications in C++.

## C++ API Reference

See the [AWSMetricsBus.h](https://github.com/aws/o3de-repo/blob/main/Gems/AWSMetrics/Code/Include/AWSMetricsBus.h) header in the `aws/o3de-repo` GitHub repository for a complete reference to the AWS Metrics C++ API.
