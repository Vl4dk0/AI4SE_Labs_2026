# dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle/store

The three repository implementations.

## Files

- `RelicVaultSorceressChronicle.java`: extends `AbstractRelicVault`.
- `PropertyStoreSorceressChronicle.java`: extends `AbstractPropertyStore`.
- `EventRepositorySorceressChronicle.java`: extends `AbstractEventRepository`; optional `ttl` on inserts; hit counts are aggregated in Java.

## Notes

- `createSchema()` creates only the store's own table; the keyspace must exist (`conn.createKeySpace()`).
- Feature `update` is delete then create.
- `purgeAuditTrail` / `purgeFeatureUsage` ignore the query and truncate the whole audit table.
- The no-argument constructors need `setConn` before use.
