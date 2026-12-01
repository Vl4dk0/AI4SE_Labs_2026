# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store

JDBC implementations; row mapping helpers are in subpackages.

## Files

- `TreasuryLedger.java`: extends `AbstractRelicVault`; features, roles, custom properties.
- `CustodyLedger.java`: extends `AbstractPropertyStore`.
- `AuditLedger.java`: extends `AbstractEventRepository`; save, hit counts, search, purge.
- `package-info.java`: package Javadoc.

## Subfolders

- [dto](dto/AGENTS.md): Hit-count DTO.
- [rowmapper](rowmapper/AGENTS.md): Spring `RowMapper` classes.

## Notes

- Tables are `FEATURES`, `ROLES`, `CUSTOM_PROPERTIES`, `PROPERTIES`, `AUDIT`, each wrapped in the `JdbcQueryBuilder` prefix and suffix, with optional schema.
- `read` loads custom properties and roles; `readAll` loads roles but not custom properties; `readGroup` loads neither.
- `update` is delete then create. Each class's `createSchema()` creates only its own tables.
- Fixed values are stored as a comma-separated string.
- `CustodyLedger.isTableExist` takes a connection from the `DataSource` and never closes it.
