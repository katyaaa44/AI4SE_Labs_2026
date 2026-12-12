# cache directory

## Purpose

Core cache abstraction and in-memory cache implementations for features and properties.

## Important files

- `DRAGONRIDERCacheManager.java`: Defines cache operations for feature and property objects.
- `DragonRiderCacheProxy.java`, `InMemoryCacheManager.java`, `InMemoryCacheEntry.java`: Provide cache proxy and in-memory cache behavior.
- `Store2CachePollingScheduler.java`, `Store2CachePollingWorker.java`: Poll stores and refresh cached entries.

## Important subdirectories

- No directly contained subdirectories.

## Relevant components and dependencies

- Uses core `Feature` and `RelicVault` types and property classes.
- Depends on the cache contracts in this package and is implemented by module-specific storage integrations.

## Documentation metadata

- Agent: AI assistant using Copilot SDK in VS Code
- Model: Copilot SDK runtime model
