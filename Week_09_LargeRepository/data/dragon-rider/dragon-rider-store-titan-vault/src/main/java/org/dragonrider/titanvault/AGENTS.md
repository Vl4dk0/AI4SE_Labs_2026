# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault

Base package; mappers and stores are in subpackages.

## Files

- `TitanVaultConnection.java`: fluent configuration; lazy `Cluster` (connection string, node list or default) and feature, property and audit buckets.
- `TitanVaultConstants.java`: ports and default bucket names.

## Subfolders

- [mapper](mapper/AGENTS.md): JSON document mappers.
- [store](store/AGENTS.md): Couchbase stores.
