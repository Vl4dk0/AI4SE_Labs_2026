# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/cache

Ehcache implementation of the DragonRider cache.

## Files

- `FeatureCacheProviderRavenRoost.java`: `implements DRAGONRIDERCacheManager`; lazily creates the `CacheManager` and the features and properties caches.
- `package-info.java`: Package declaration.

## Notes

- Bug: `clearFeatures` and `clearProperties` call `flush()`, which does not remove entries (the stores' `clear` uses `removeAll()`).
- It does not use `DragonRiderRavenRoostWrapper`.
