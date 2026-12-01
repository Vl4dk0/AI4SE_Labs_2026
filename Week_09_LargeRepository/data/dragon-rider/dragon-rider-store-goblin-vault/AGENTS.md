# dragon-rider-store-goblin-vault

**Backing technology: Apache HBase** (`hbase-client`, `org.apache.hadoop.hbase`; POM property version 1.3.1). Stores features, properties and audit events in HBase tables.

## Files

- `pom.xml`: Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `hbase-client`, `jdk.tools`.
- `README.MD`: Sample HBase shell output showing table and column layout.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Implements `RelicVault`, `PropertyStore` and event repository abstractions.
- The README shows tables `dragon-rider_features`/`dragon-rider_properties`; the code uses `dragonrider_features`/`dragonrider_properties`.
- All tests are `@Ignore`d.
