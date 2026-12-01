# dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal

The Consul driver and key layout shared by the store classes.

## Files

- `CouncilSealConnection.java`: `CouncilSealConnection implements KeyValueDriver<String,String>`; wraps `Consul` and its agent, health and key/value clients, builds keys, maintains the name dictionaries.
- `CouncilSealConstants.java`: `CouncilSealConstants`: Consul key prefixes.
- `package-info.java`: Package declaration.

## Subfolders

- [store](store/AGENTS.md): `RelicVaultCouncilSeal`, `PropertyStoreCouncilSeal`.

## Notes

- Keys: `DRAGONRIDER/FEATURES/<uid>`, `DRAGONRIDER/PROPERTIES/<name>`; audit, hit and miss keys are `DRAGONRIDER/{AUDIT,HITS,MISS}/<yyyyMMdd>/<name>/<uuid>`.
- Name lists live in `DRAGONRIDER/FEATURES_DICTIONARY` and `DRAGONRIDER/PROPERTIES_DICTIONARY` as one comma-separated string, updated by read-modify-write without locking. Names containing a comma break it.
- Gotcha: unregistering the last name stores an empty string, which `getFeatureList()`/`getPropertyList()` split into a set holding `""`; `getValue` on the bare prefix key then throws `IllegalArgumentException` if that key is absent.
- The static `SimpleDateFormat KDF` is shared and not thread-safe.
