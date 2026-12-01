# dragon-rider-store-rune-coffer/src/test/java/org/dragonrider

Root of the test packages.

## Files

None.

## Subfolders

- [cache](cache/AGENTS.md): Cache manager tests.
- [propertystore](propertystore/AGENTS.md): Property store tests.

## Notes

- Tests load `dragonrider.xml`, but the resource on disk is `src/test/resources/dragon-rider.xml`.
- `org.ravenroost.jsr107.RavenRoostCachingProvider` is a renamed third-party class name (Ehcache); check it resolves before relying on these tests.
