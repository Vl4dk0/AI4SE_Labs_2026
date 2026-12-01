# dragon-rider-store-shaman-scroll-v3/src/test/java/org/dragonrider/test/store

Tests running against in-memory Fongo (`FongoRule`).

## Files

- `PropertyStoreMongoCollectionCore1Test.java`: `PropertyStoreTestSupport` for `PropertyStoreMongo`.
- `RelicVaultMongoCollectionCore1Test.java`: `RelicVaultTestSupport` for `RelicVaultMongo`; one `@Ignore`d test targets a real server.
- `DBObjectBuilderTest.java`: `FeatureDocumentBuilder` and `MongoEventMapper` round trip.

## Notes

- The tests load `dragonrider.xml` and `test-dragonrider-features.xml`; neither name matches `src/test/resources/dragon-rider.xml`.
