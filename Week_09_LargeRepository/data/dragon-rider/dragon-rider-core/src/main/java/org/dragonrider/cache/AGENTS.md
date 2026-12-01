# dragon-rider-core/src/main/java/org/dragonrider/cache

Caching of features and properties in front of the stores.

## Files
- `DRAGONRIDERCacheManager.java` - cache provider interface (put/get/evict/clear/list, native cache, provider name).
- `DragonRiderCacheProxy.java` - implements both `RelicVault` and `PropertyStore`; cache-aside on `read`/`readProperty`, evicts on writes.
- `InMemoryCacheManager.java` - default provider using `WeakHashMap`s with TTL (default 3600 s).
- `InMemoryCacheEntry.java` - value with insertion time and TTL in seconds.
- `Store2CachePollingScheduler.java` - single daemon thread running the worker (`start(delayMillis)`, `stop`).
- `Store2CachePollingWorker.java` - reloads all features and properties from the source stores into a cache.
- `package-info.java` - package Javadoc.

## Notes
- New cache backends implement `DRAGONRIDERCacheManager` (several `dragon-rider-store-*` modules do).
- `readAll`, `readGroup`, `readAllGroups` and `readAllProperties` always go to the target store.
- The proxy constructor creates a poller, but polling starts only with `startPolling(delay)`. After `stop()` the scheduler's executor is null and cannot be restarted.
- A worker built from a `DragonRiderCacheProxy` fills a fresh `InMemoryCacheManager` and swaps it into the proxy, replacing the configured provider.
- `InMemoryCacheManager` is not synchronized.
