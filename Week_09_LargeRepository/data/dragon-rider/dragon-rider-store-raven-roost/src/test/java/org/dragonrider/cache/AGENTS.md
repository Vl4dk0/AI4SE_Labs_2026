# dragon-rider-store-raven-roost/src/test/java/org/dragonrider/cache

Tests of `FeatureCacheProviderRavenRoost`, alone and behind `DragonRiderCacheProxy`.

## Files

- `RavenRoostCacheManagerTest.java`: `AbstractCacheManagerJUnitTest`.
- `RavenRoostCacheManagerTest2.java`: Cache population and eviction through `DragonRider`.
- `RavenRoostCacheProviderTest.java`: `RelicVaultTestSupport` over the cache proxy.
- `RavenRoostCacheProviderBisTest.java`: `PropertyStoreTestSupport` over the cache proxy.

## Notes

- The proxy tests load `test-ravenroostProvider.xml`; the module's fixture is named `test-raven-roostProvider.xml`.
