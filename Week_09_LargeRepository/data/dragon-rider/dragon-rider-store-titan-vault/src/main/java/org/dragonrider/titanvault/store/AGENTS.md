# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault/store

Store implementations.

## Files

- `RelicVaultTitanVault.java`: extends `AbstractRelicVault`.
- `PropertyStoreTitanVault.java`: extends `AbstractPropertyStore`.
- `EventRepositoryTitanVault.java`: placeholder with only `queryView` printing rows; does not implement `EventRepository`.

## Notes

- `createSchema()` throws `UnsupportedOperationException`.
- `readAll` / `readAllProperties` run `SELECT *` N1QL (needs a primary index); group operations filter `readAll()` in memory.
- `clear()` flushes the bucket (it must be flushable).
