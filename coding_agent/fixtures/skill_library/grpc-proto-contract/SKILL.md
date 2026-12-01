---
name: grpc-proto-contract
description: Design backwards-compatible Protobuf contracts, gRPC streaming, and interceptor pipelines.
compatibility: python >= 3.10
metadata:
  category: software-engineering
  tags: grpc, protobuf, api, microservices
---
# gRPC & Protobuf Backward Compatibility Guidelines
## Invariants:
1. Never change the tag number or type of an existing Protobuf field; use `reserved` for deleted fields.
2. All request and response messages must include standard status codes and structured metadata trailers.
3. Implement client deadline propagation to cancel unneeded downstream work on client timeout.
