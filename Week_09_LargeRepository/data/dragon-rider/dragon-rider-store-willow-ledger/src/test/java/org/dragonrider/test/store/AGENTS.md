# dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store

Tests on embedded HSQLDB, mostly extending the shared suites.

## Files

- `WillowLedgerRelicVaultTest.java`, `WillowLedgerEmbedDataSourceStoreTest.java`, `WillowLedgerRelicVaultTestInitXml.java`: feature store suites.
- `WillowLedgerXMLDataSourceStoreTest.java`: feature store wired by `applicationContext-jdbc-test.xml`.
- `WillowLedgerRelicVaultPrefixTest.java`, `WillowLedgerPropertyStorePrefixTest.java`: prefix `T_DRAGONRIDER_` and suffix `_01`.
- `WillowLedgerPropertyStoreTest.java`: property store suite.
- `WillowLedgerEventRepositoryTest.java`: event repository suite.
- `WillowLedgerStoresCreateSchema.java`: `createSchema()` with and without a database schema.
- `TestWillowLedgerErrors.java`: missing `DataSource` throws `IllegalStateException`.

## Notes

- Most setups load `classpath:schema-ddl.sql` (from core) then `ff-store.sql`.
