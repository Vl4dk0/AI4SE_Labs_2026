# dragon-rider-store-willow-ledger

**Technology: relational database over JDBC (Spring `JdbcTemplate`, `spring-jdbc`); HSQLDB in tests.** Feature store (`TreasuryLedger`), property store (`CustodyLedger`) and event repository (`AuditLedger`).

## Files

- `pom.xml`: depends on `dragon-rider-core`, `spring-jdbc`, `spring-context`; `hsqldb` and `spring-test` for tests.

## Subfolders

- [src](src/AGENTS.md): Sources and tests.

## Notes

- SQL text is not here: `JdbcQueryBuilder`, `JdbcUtils` and `schema-ddl.sql` live in `dragon-rider-core`.
