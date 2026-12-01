---
name: react-bundle-optimization
description: Optimize React frontend bundles, code splitting, dynamic imports, and Webpack/Vite chunk analysis.
compatibility: python >= 3.10
metadata:
  category: frontend
  tags: react, webpack, vite, performance
---
# React Frontend Bundle Optimization
## Invariants:
1. Initial uncompressed JavaScript bundle payload must not exceed 250KB.
2. Heavy third-party modules (e.g. charting, editors) must be loaded dynamically via `React.lazy()` and `Suspense`.
3. Enable Brotli/Gzip compression with immutable caching headers for content-hashed assets.
