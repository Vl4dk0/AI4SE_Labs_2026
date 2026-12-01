# dragon-rider-store-ember-ledger/src/main/java/org/dragonrider/emberledger

The two adapters between DragonRider properties and Archaius.

## Files

- `PropertyStoreEmberLedger.java`: `extends PropertyStoreGuildCharter`; built from an `AbstractConfiguration` or a `PropertyStore` (wrapped in `DragonCharter`).
- `DragonRiderPolledConfigurationSource.java`: `implements PolledConfigurationSource`; `poll` returns a full `PollResult` of all properties as strings.

## Notes

- The constructor installs the configuration into the global `ConfigurationManager` only if none is installed yet.
- `poll` throws `IllegalStateException` when no `PropertyStore` is set.
