# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/ravenroost

Cache manager bootstrap shared by the stores.

## Files

- `DragonRiderRavenRoostWrapper.java`: Creates the `CacheManager` from a `Configuration`, a classpath XML file or the default, and the two caches.
- `DRAGONRIDERRavenRoostConstants.java`: Cache names `dragonriderCacheFeatures`, `dragonriderCacheProperties`; default TTL/TTI constants.
- `package-info.java`: Package declaration.

## Notes

- The cache names are duplicated in the wrapper and the constants class.
- A missing XML resource raises `IllegalArgumentException`.
