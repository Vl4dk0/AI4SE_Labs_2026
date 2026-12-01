# dragon-rider-core/src/test/java/org/dragonrider/test/property

Tests for properties and property stores.

## Files
- `AbstractPropertyStoreJunitTest.java` - `PropertyStore` contract; subclasses implement `initPropertyStore`.
- `InMemoryPropertiesStoreTest.java` - in-memory store.
- `EstateLedgerTest.java` - JDBC store on HSQLDB.
- `EstateLedgerPrefixTest.java` - custom table prefix/suffix.
- `EstateLedgerSchemaTest.java` - `createSchema`.
- `EstateLedgerErrorTest.java` - SQL errors with a mocked `DataSource`.
- `PropertyTest.java` - property types.
- `PropertyFactoryTest.java` - factory.
- `MultiValuedPropertyTest.java` - list, set and map properties.
- `CardinalPoint.java` - sample enum property fixture.
