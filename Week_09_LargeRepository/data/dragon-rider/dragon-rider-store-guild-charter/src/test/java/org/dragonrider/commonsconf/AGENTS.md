# dragon-rider-store-guild-charter/src/test/java/org/dragonrider/commonsconf

Tests for both adapters.

## Files

- `PropertyStoreGuildCharterTest.java`: `PropertyStoreTestSupport` over `PropertiesConfiguration("application.properties")`.
- `DragonCharterTest.java`: Unit tests of `DragonCharter` over an `InMemoryPropertyStore`.
- `GuildCharterWithPropertyStoreTest.java`: Uses `DragonCharter` inside a `CompositeConfiguration`.

## Notes

- Tests load `dragonrider-configuration.xml` and `dragonrider-properties.xml`; the module's fixtures are named `dragon-rider-*.xml`.
- Fixed-value and typed-update contract tests are `@Ignore`d.
