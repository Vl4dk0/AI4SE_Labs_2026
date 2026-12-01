# dragon-rider-store-ember-ledger

**Backing technology: Netflix Archaius** (`archaius-core`, `com.netflix.config`; POM property version 0.7.3), layered on `dragon-rider-store-guild-charter` (Apache Commons Configuration). Works both ways: a `PropertyStore` over Archaius, and a `PropertyStore` as an Archaius source.

## Files

- `pom.xml`: Depends on `dragon-rider-store-guild-charter`, `archaius-core`, `spring-core`, `spring-context`.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Only `PropertyStore` is provided; no feature store or event repository.
