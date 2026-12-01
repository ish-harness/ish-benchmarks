---
name: datadog-apm-tracing
description: Configure Datadog APM distributed tracing, W3C traceparent headers, span tags, and sampling rules.
compatibility: python >= 3.10
metadata:
  category: observability
  tags: datadog, apm, tracing, opentelemetry
---
# Datadog APM Distributed Tracing Standards
## Invariants:
1. All HTTP and gRPC service clients must propagate W3C standard `traceparent` and `tracestate` headers.
2. Database queries must have bind parameters scrubbed from span resource names to protect PII.
3. Configure head-based sampling to retain 100% of error traces and 10% of nominal traffic.
