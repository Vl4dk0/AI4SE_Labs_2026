# dragon-rider-store-storm-forge

**Technology: Hazelcast (through its JCache provider, `HazelcastServerCachingProvider`).** Thin specialisation of `dragon-rider-store-rune-coffer`: it only supplies a Hazelcast-backed cache manager.

## Files

- `pom.xml`: depends on `dragon-rider-store-rune-coffer` and `com.hazelcast:hazelcast`.

## Subfolders

- [src](src/AGENTS.md): Sources and tests.

## Notes

- Store behaviour lives in `../dragon-rider-store-rune-coffer`.
