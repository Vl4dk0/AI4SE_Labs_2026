# dragon-rider-core/src/main/java/org/dragonrider/store/kv

Backend-neutral base classes for key/value stores.

## Files
- `KeyValueDriver.java` - driver interface: raw key/value operations, key naming, feature/property registries, audit keys.
- `KeyValueRelicVault.java` - abstract `RelicVault` using a driver and a `FeatureMapper`.
- `KeyValuePropertyStore.java` - `PropertyStore` using a driver and a `PropertyMapper`.
- `KeyValueEventRepository.java` - writes events (hit, miss, audit-trail keys) with an `EventMapper`.

## Notes
- Used by `dragon-rider-store-council-seal`.
- `KeyValueEventRepository` is write-only: queries return `null`, purges and `createSchema` do nothing. Its `eventMapper` field has no constructor or setter, so a subclass must assign it.
