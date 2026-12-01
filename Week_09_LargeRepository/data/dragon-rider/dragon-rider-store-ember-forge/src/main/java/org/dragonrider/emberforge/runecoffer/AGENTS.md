# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge/runecoffer

Hand-written `javax.cache` `CachingProvider`/`CacheManager` wrappers around Ignite.

## Files

- `EmberForgeCachingProviderImpl.java`: `implements CachingProvider`; holds the `EmberForge` instance and a single `CacheManager`.
- `EmberForgeCachingManagerImpl.java`: `implements CacheManager`; `createCache` uses `getOrCreateCache` with `TRANSACTIONAL` atomicity.

## Notes

- `getClassLoader()` calls itself (infinite recursion).
- `getCache(name)` calls `createCache(name, null)`, which dereferences the null configuration.
- `createCache` casts the argument to Ignite `CacheConfiguration`; another JCache `Configuration` type would fail the cast. `getCache(name, keyType, valueType)` ignores the types and passes a new `CacheConfiguration`.
- `enableManagement`, `enableStatistics`, `isClosed`, `unwrap` throw `UnsupportedOperationException`.
