# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/feature

Feature persistence.

## Files

- `RelicVaultPhoenixVault.java`: extends `AbstractRelicVault`; creates the table on construction.
- `FeaturePhoenixVaultClient.java`: item operations, group queries via the global secondary index, table creation, `clearTable`.
- `FeaturePhoenixVaultMapper.java`: `FeatureMapper<Item>`; attributes `featureUid`, `enable`, `description`, `groupName`, `strategy` (JSON), `role` (string set), `properties` (map of JSON).

## Notes

- `clear()` deletes and recreates the table; `update` is delete then create.
- The mapper removes an empty role from the caller's permission set.
