# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault

Shared DynamoDB plumbing; stores are in `feature` and `property`.

## Files

- `PhoenixVaultClient.java`: abstract table client (get/delete item, `tableExists`, `deleteTable`); loads overrides from classpath file `dragonrider-phoenixvault.properties`.
- `PhoenixVaultConstants.java`: config keys, default table, index and attribute names.

## Subfolders

- [feature](feature/AGENTS.md): DynamoDB feature store.
- [property](property/AGENTS.md): DynamoDB property store.

## Notes

- `billingMode`, RCU and WCU are set only inside `loadProperties`, which runs only if the properties file exists. Without it, creating a missing table throws `NullPointerException` at `billingMode.equals`.
- When the file exists, its table name (or the default) overrides the constructor argument.
