# dragon-rider-store-ember-forge

**Backing technology: Apache Ignite** (`ignite-core`; POM property version 1.9.0), used as a JSR107 (JCache) provider on top of `dragon-rider-store-rune-coffer`.

## Files

- `pom.xml`: Depends on `dragon-rider-store-rune-coffer` and `ignite-core`.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Provides a cache manager, a `RelicVault` and a `PropertyStore`; the store logic itself is in `dragon-rider-store-rune-coffer`. No event repository.
