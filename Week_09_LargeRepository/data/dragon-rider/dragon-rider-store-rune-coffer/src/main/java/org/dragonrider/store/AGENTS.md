# dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/store

Feature and property stores that keep all data in the JCache caches.

## Files

- `PropertyStoreRuneCoffer.java`: extends `AbstractPropertyStore`; CRUD on the properties cache.
- `RelicVaultRuneCoffer.java`: extends `AbstractRelicVault`; feature CRUD, enable/disable, roles and groups.
- `package-info.java`: package Javadoc.

## Notes

- Group operations have no index: they call `readAll()` and filter by `Feature.getGroup()`.
- `removeFromGroup` checks that the group exists, not that the feature belongs to it.
- No event repository in this module.
