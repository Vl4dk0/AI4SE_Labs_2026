# dragon-rider-store-knot-weaver/src/test/java/org/dragonrider/knotweaver

Tests running against an impermanent database from `TestGraphDatabaseFactory`.

## Files

- `RelicVaultKnotWeaverTest.java`: `RelicVaultTestSupport` contract.
- `PropertyStoreKnotWeaverTest.java`: `PropertyStoreTestSupport` contract plus `testDefaultInit`.
- `RelicVaultKnotWeaverLimitTest.java`: Edge cases: deleting last element, changing group, invalid group.
- `RelicVaultKnotWeaverSchemaTest.java`: Calls `createSchema()` twice.
- `KnotWeaverMapperTest.java`: Mapper tests with Mockito nodes.
