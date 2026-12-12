# cache directory

## Purpose

Production cache integration for the Raven Roost storage module.

## Important files

- `FeatureCacheProviderRavenRoost.java`: Implements cache operations with Raven Roost/Ehcache APIs.
- `package-info.java`: Documents the cache package.

## Important subdirectories

- No directly contained subdirectories.

## Relevant components and dependencies

- Implements `DRAGONRIDERCacheManager` using `CacheManager`, `Cache`, and `Element`.
- Depends on Raven Roost configuration and core feature/property types.

## Documentation metadata

- Agent: AI assistant using Copilot SDK in VS Code
- Model: Copilot SDK runtime model
