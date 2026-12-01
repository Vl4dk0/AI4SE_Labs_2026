# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/property

Property persistence.

## Files

- `PropertyStorePhoenixVault.java`: extends `AbstractPropertyStore`; creates the table on construction.
- `PropertyPhoenixVaultClient.java`: item operations and table creation.
- `PropertyPhoenixVaultMapper.java`: `PropertyMapper<Item>`; attributes `name`, `currentValue`, `type`, `description`, `fixedValues`.

## Notes

- `clear()` deletes and recreates the table.
