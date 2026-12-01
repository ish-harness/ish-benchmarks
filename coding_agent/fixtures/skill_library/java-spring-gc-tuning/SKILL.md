---
name: java-spring-gc-tuning
description: Tune Java Spring Boot JVM garbage collection, ZGC vs G1GC ergonomics, and heap memory headroom.
compatibility: python >= 3.10
metadata:
  category: software-engineering
  tags: java, spring-boot, jvm, garbage-collection
---
# Java Spring Boot JVM & GC Optimization
## Invariants:
1. For low-latency microservices, configure ZGC (`-XX:+UseZGC`) to guarantee sub-millisecond GC pauses.
2. Heap sizing (`-Xms` and `-Xmx`) must be identical in production containers to eliminate dynamic resizing overhead.
3. MaxDirectMemorySize must be explicitly budgeted when using Netty or gRPC to prevent container OOMKills.
