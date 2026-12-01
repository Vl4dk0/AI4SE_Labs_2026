# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/store

Store implementations; each operation opens its own HBase `Connection`.

## Files

- `RelicVaultGoblinVault.java`: `extends AbstractRelicVault`; `update` is delete then create; `clear` truncates the table.
- `PropertyStoreGoblinVault.java`: `extends AbstractPropertyStore`.
- `EventRepositoryGoblinVault.java`: `extends AbstractEventRepository`; scans with `SingleColumnValueFilter`s and aggregates client-side.

## Notes

- Bug: `getAuditTrail` adds `ACTION_CHECK_OK` to the action filter, then keeps only non-check actions (create, update, toggle, ...). With no caller-supplied action filters it returns nothing.
- `purgeAuditTrail` adds the same filter, so by default it deletes only check-OK events; `purgeFeatureUsage` delegates to it.
- These methods mutate the caller's `EventQueryDefinition` action filters.
- `createSchema()` must be called to create each table.
