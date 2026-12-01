# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/store

Stores that keep domain objects directly as `Element` values.

## Files

- `RelicVaultRavenRoost.java`: `extends AbstractRelicVault`; key is feature uid; groups computed from `readAll`.
- `PropertyStoreRavenRoost.java`: `extends AbstractPropertyStore`; key is property name.
- `EventRepositoryRavenRoost.java`: `extends AbstractEventRepository`; stub: `saveEvent` returns false, queries return null.
- `package-info.java`: Package declaration.

## Notes

- Data lives in a cache, so eviction and expiry settings of the Ehcache configuration apply to stored features and properties.
