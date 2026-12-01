# dragon-rider-store-guild-charter

**Backing technology: Apache Commons Configuration** (`commons-configuration`; POM property version 1.10). Bridges in both directions between a Commons `Configuration` and a DragonRider `PropertyStore`.

## Files

- `pom.xml`: Depends on `dragon-rider-core` and `commons-configuration`.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Java package is `org.dragonrider.commonsconf`.
- Only properties are covered; `dragon-rider-store-ember-ledger` builds on this module.
