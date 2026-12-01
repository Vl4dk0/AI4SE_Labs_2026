# dragon-rider-core/src/main/java/org/dragonrider/audit/repository

Event persistence and usage statistics.

## Files
- `EventRepository.java` - interface: save, lookup by UUID, hit counts, pie/bar charts, history, audit trail, purge, `createSchema`.
- `AbstractEventRepository.java` - builds charts from the hit-count maps; date keys (`yyyyMMdd`).
- `InMemoryEventRepository.java` - default; separate per-day maps for `checkOn`, `checkOff` and other (audit trail) events.
- `SettlementLedger.java` - JDBC implementation on the audit table, using `JdbcQueryBuilder` and `JdbcEventMapper`.
- `package-info.java` - package Javadoc.

## Notes
- The key/value variant is `store/kv/KeyValueEventRepository`.
- In `InMemoryEventRepository`, `purgeAuditTrail` and `purgeFeatureUsage` remove from a `TreeSet` while iterating it, which can throw `ConcurrentModificationException`.
- `SettlementLedger` hit-count queries apply only the time window, not the other `EventQueryDefinition` filters; `getEventByUUID` ignores the timestamp.
- `SettlementLedger.purgeFeatureUsage` and `JdbcQueryBuilder.buildWhereClause` add action filters to the caller's query object.
- `orderBarDecrecent` sorts bars in ascending order.
