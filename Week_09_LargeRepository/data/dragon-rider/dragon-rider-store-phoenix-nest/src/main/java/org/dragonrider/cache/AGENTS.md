# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/cache

Redis implementation of the DragonRider cache.

## Files

- `DragonRiderCacheManagerPhoenixNest.java`: `implements DRAGONRIDERCacheManager`; entries are JSON with a TTL (`DEFAULT_TTL` = 900000000 s).
- `package-info.java`: Package declaration.

## Notes

- Bug: `clearProperties` passes the literal pattern `DRAGONRIDER_PROPERTY_*` to `del`, which does not expand wildcards; `clearFeatures` scans first and works.
- Cache keys are the same prefixes the stores use (`DRAGONRIDER_FEATURE_`, `DRAGONRIDER_PROPERTY_`), so cache and store on one Redis database collide.
- `listCached*Names` return full keys including the prefix.
- `getFeatureNativeCache`/`getPropertyNativeCache` hand out a pooled `Jedis` that the caller must close.
