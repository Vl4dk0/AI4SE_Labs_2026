# dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle

Cassandra access layer shared by the stores.

## Files

- `SorceressChronicleConnection.java`: lazy `Cluster`/`Session`; `createKeySpace`, `dropSchema`, `isColumnFamilyExist`.
- `SorceressChronicleQueryBuilder.java`: all CQL strings, including table DDL and audit search.
- `SorceressChronicleMapper.java`: static `Row` to `Feature`, `Property`, `Event`.
- `SorceressChronicleConstants.java`: ports, default keyspace `dragonrider` (replication factor 3), table and column names, default credential constants.

## Subfolders

- [store](store/AGENTS.md): Cassandra store implementations.

## Notes

- Tables: `features` (PK `UID`; `ENABLE` int, `ROLES` set, `PROPERTIES` map of name to property JSON, `STRATEGY` JSON; index on `GROUPNAME`), `properties` (PK `UID`, `CLAZZ`, `VALUE`, `FIXEDVALUES` set), `audit` (PK `UID`; queries use `ALLOW FILTERING`).
- Audit filters and `cqlGrantRoleOnFeature` concatenate values into CQL (no bind parameters).
- `cqlSearchAudit` callers add `ACTION_CHECK_OK` into the passed `EventQueryDefinition` (mutates it).
