# dragon-rider-store-willow-ledger/src/test/resources

Test schema, data and wiring.

## Files

- `applicationContext-jdbc-test.xml`: embedded HSQL, transaction manager, `TreasuryLedger` bean.
- `ff-store.sql`: seed data for default table names.
- `schemanamed-ff-store.sql`: seed data qualified with schema `DRAGONRIDER`.
- `ddl-prefix-schema.sql`: tables with prefix and suffix.
- `ddl-prefix-data.sql`: seed data for them.

## Notes

- The context XML names classes as `org.dragon-rider...` (for example `org.dragon-rider.willow-ledger.store.TreasuryLedger`), which do not match the Java packages; the SQL `CLAZZ` and strategy values use the same `org.dragon-rider` prefix.
