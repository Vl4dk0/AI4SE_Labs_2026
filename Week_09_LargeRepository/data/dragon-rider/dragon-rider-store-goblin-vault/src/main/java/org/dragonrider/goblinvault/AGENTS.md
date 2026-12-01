# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault

HBase connection handling and the schema constants.

## Files

- `GoblinVaultConnection.java`: Builds the Hadoop `Configuration` (ZooKeeper quorum/port, XML file or given object); `createTable`, `truncateTable`, `listTablesName`.
- `GoblinVaultConstants.java`: ZooKeeper/port settings, table, column family and column names.

## Subfolders

- [mapper](mapper/AGENTS.md): Domain object to HBase `Put`/`Result` mappers.
- [store](store/AGENTS.md): HBase stores.

## Notes

- Schema: `dragonrider_features` (families `f` core, `p` custom properties), `dragonrider_properties` (family `p`), `dragonrider_audit` (family `evt`). Row key is feature uid, property name or event uuid.
- Configuration keys are spelled `goblinvault.zookeeper.*`; the default constructor uses `localhost:2181`.
