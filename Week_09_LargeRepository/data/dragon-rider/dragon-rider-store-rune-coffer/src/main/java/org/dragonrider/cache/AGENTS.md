# dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/cache

Holds the JCache access layer used by both stores.

## Files

- `DragonRiderRuneCofferManager.java`: implements `DRAGONRIDERCacheManager`; creates or reuses caches `dragonriderFeatures` (`String` to `Feature`) and `dragonriderProperties` (`String` to `Property`) from a `CachingProvider` or provider class name; put/get/evict/clear.
- `package-info.java`: package Javadoc.

## Notes

- Caches are keyed by `Feature.getUid()` and `Property.getName()`, configured store-by-value with statistics off: a mutated object must be put back.
- `initCachingProvider` swallows `RuntimeException` and returns `null`; the failure shows up later as `IllegalStateException` from `getCachingProvider()`.
- The no-argument constructor does not initialise the caches.
