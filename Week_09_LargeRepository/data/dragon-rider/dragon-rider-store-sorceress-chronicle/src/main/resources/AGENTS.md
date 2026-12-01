# dragon-rider-store-sorceress-chronicle/src/main/resources

Reference schema script.

## Files

- `ddl-create.-cql.sql`: CQL for keyspace, three tables and sample audit rows.

## Notes

- No Java code in this module reads it, and it differs from `SorceressChronicleQueryBuilder` (audit `custom` column and `duration int` versus `KEYS` and `bigint`). It also writes the keyspace as `dragon-rider`, unlike the code default `dragonrider`.
