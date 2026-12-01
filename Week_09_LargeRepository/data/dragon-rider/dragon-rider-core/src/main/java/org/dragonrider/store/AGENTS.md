# dragon-rider-core/src/main/java/org/dragonrider/store

Feature stores (`RelicVault` implementations) and the shared JDBC SQL layer.

## Files
- `AbstractRelicVault.java` - generic roles, groups, enable/disable, import (also from XML), assertions, `toJson`.
- `InMemoryRelicVault.java` - default store: feature map plus group index, loadable from XML or a map.
- `RelicLedger.java` - JDBC store over features, roles and custom-properties tables.
- `JdbcQueryBuilder.java` - builds all SQL (features, properties, audit); table prefix (default `DRAGONRIDER_`), suffix and schema; DDL for `createSchema`.
- `JdbcStoreConstants.java` - column names and fixed SQL strings with default table names.
- `JdbcFeatureMapper.java` - row to `Feature`, instantiating the strategy.
- `JdbcEventMapper.java` - row to `Event`.
- `package-info.java` - package Javadoc.

## Subfolders
- [`kv/AGENTS.md`](kv/AGENTS.md) - base classes for key/value backends.

## Notes
- Custom table names or schema: `setQueryBuilder` on `RelicLedger`, `EstateLedger`, `SettlementLedger`. The `JdbcStoreConstants.SQL_*` strings do not follow it.
- `RelicLedger.createSchema` creates only features, custom-properties and roles tables. The generated foreign keys do not include the schema prefix.
- `RelicLedger.create`/`delete` are transactional; `update` is not.
- Strategy parameters are stored through `MappingUtil.fromMap` (`k=v&k=v`, no escaping), so a value containing `&` (such as an `&` expression) is truncated on read.
- `buildWhereClause` concatenates audit filter values into SQL (injection risk).
- `InMemoryRelicVault.clear` does not clear its group index.
- DDL from `JdbcQueryBuilder` and `src/main/resources/schema-ddl.sql` differ in some column sizes (e.g. audit `EVT_NAME`).
