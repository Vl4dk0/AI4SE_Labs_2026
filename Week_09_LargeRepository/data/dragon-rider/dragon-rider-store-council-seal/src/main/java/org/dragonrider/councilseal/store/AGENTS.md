# dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal/store

Thin store classes binding the core key/value stores to `CouncilSealConnection`.

## Files

- `RelicVaultCouncilSeal.java`: `extends KeyValueRelicVault<String>` with `JsonStringFeatureMapper`.
- `PropertyStoreCouncilSeal.java`: `extends KeyValuePropertyStore<String>` with `JsonStringPropertyMapper`.
- `package-info.java`: Package declaration.

## Notes

- Javadoc mentions RuneCoffer (JSR107); the code uses Consul only.
