# dragon-rider-store-ember-ledger/src/test/java/org/dragonrider/emberledger

Tests for both directions of the integration.

## Files

- `PropertyStoreEmberLedgerCommonsConfTest.java`: `PropertyStoreTestSupport` over `PropertyStoreEmberLedger(new DragonCharter(InMemoryPropertyStore))`.
- `PropertyStoreEmberLedgerPolledSourceTest.java`: `PropertyStoreTestSupport` over a polled `DynamicConfiguration`.
- `PropertyStoreAsEmberLedgerInputTest.java`: Reads DragonRider properties through `DynamicPropertyFactory`; prints values, no assertions.

## Notes

- Fixed-value and typed-update tests are `@Ignore`d: values are plain strings.
- The tests load `dragonrider-properties.xml`; the module's fixture is named `dragon-rider-properties.xml`.
- Archaius `ConfigurationManager` is global state shared within a JVM.
