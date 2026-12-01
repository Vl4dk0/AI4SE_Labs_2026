# dragon-rider-core/src/test/java/org/dragonrider/test/store

Tests for feature stores.

## Files
- `CoreRelicVaultTestSupport.java` - large `RelicVault` contract; subclasses implement `initStore`. Also reused by audit-proxy and cache tests.
- `InMemoryRelicVaultTest.java` - in-memory store.
- `RelicLedgerCoreTest.java` - JDBC store contract, plus `JdbcQueryBuilder` calls.
- `RelicLedgerXmlTest.java` - JDBC store initialised from XML.
- `RelicLedgerPrefixTest.java` - custom table prefix/suffix.
- `RelicLedgerSchemaTest.java` - schema creation, named DB schema, custom properties.
- `RelicLedgerErrorTest.java` - SQL errors with mocks.
- `RelicLedgerTestInvalidData.java` - bad rows and unknown strategy class.
- `JdbcFeatureDataSourceTest.java` - `JdbcUtils` close/rollback on a pooled HSQLDB data source.
