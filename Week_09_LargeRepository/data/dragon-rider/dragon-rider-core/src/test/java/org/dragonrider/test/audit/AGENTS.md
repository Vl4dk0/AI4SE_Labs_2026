# dragon-rider-core/src/test/java/org/dragonrider/test/audit

Tests for `org.dragonrider.audit` and its sub-packages.

## Files
- `AbstractEventRepositoryTest.java` - contract tests; subclasses implement `initRepository`.
- `InMemoryEventRepositoryTest.java` - runs the contract on `InMemoryEventRepository`.
- `SettlementLedgerTest.java` - runs it on `SettlementLedger` with HSQLDB.
- `SettlementLedgerSchemaTest.java` - `createSchema`.
- `SettlementLedgerWithSchema.java` - persistence in a named DB schema (class name lacks the `Test` suffix).
- `AuditBeanTest.java` - hit counter, builder, series, query definition, chart beans.
- `EventWorkerTest.java` - worker, publisher errors, rejection handler.
- `RelicVaultAuditProxyTest.java` - feature store contract through the audit proxy.
- `PropertyStoreAuditProxyTest.java` - property store contract through the audit proxy.
