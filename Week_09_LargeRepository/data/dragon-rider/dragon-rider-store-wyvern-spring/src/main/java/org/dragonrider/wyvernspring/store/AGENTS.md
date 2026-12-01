# dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring/store

The three repository implementations.

## Files

- `RelicVaultWyvernSpring.java`: extends `AbstractRelicVault`.
- `PropertyStoreWyvernSpring.java`: extends `AbstractPropertyStore`.
- `EventRepositoryWyvernSpring.java`: extends `AbstractEventRepository`; hit counts aggregated in Java.

## Notes

- `createSchema()` only flushes the index.
- `removeFromGroup` sets `group` to `""` and `readAllGroups` filters only `null`.
- `purgeAuditTrail` ignores its query and deletes only the hits of one unsized search.
- Lookups use `matchQuery` (analysed match), not an exact term.
