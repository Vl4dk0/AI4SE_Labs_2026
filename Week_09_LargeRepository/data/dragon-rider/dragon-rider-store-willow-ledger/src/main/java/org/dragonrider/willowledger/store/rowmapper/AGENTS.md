# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/rowmapper

`ResultSet` to domain object mapping.

## Files

- `FeatureRowMapper.java`: core `Feature` fields and strategy.
- `CustomPropertyRowMapper.java`: extends `JdbcPropertyMapper`.
- `EventRowMapper.java`: extends `JdbcEventMapper`.
- `HitCountRowMapper.java`: grouped column and `NB` count into `HitCountDto`.
- `RoleRowMapper.java`: accumulates roles per feature id; stateful, one instance per query.
- `package-info.java`: package Javadoc.
