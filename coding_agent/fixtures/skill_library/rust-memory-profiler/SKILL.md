---
name: rust-memory-profiler
description: Profile Rust binaries for memory leaks, heap allocation hotspots, and zero-copy deserialization.
compatibility: python >= 3.10
metadata:
  category: software-engineering
  tags: rust, memory, profiling, performance
---
# Rust Memory Profiling & Zero-Copy Architecture
## Invariants:
1. Use `&str` and borrowed slices rather than `String` clones in hot serialization paths.
2. Utilize jemalloc or mimalloc as global allocator for multithreaded allocation performance.
3. Validate unsafe blocks with Miri under continuous integration to guarantee undefined-behavior freedom.
