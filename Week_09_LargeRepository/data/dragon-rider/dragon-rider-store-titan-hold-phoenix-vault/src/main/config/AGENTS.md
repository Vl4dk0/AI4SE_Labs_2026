# dragon-rider-store-titan-hold-phoenix-vault/src/main/config

CLI-style DynamoDB table definitions.

## Files

- `create-feature-phoenix-vault-table.json`: feature table, hash key `featureUid`, global index on `groupName`.
- `create-property-phoenix-vault-table.json`: property table, hash key `name`.

## Notes

- Their table and index names (`dragonridergonriderfeatures`, ...) differ from the Java defaults in `PhoenixVaultConstants` (`dragonrider-features`, `dragonrider-feature-groups`, `dragonrider-properties`).
