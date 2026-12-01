# dragon-rider-store-rune-coffer

**Technology: JCache (JSR-107, `javax.cache:cache-api`).** Provider-neutral cache-backed feature and property stores, plus the cache manager they share. No provider is a runtime dependency; the JSR-107 RI, Ehcache and Hazelcast are test scope.

## Files

- `pom.xml`: depends on `dragon-rider-core` and `cache-api`; compiles with Java 1.8.
- `.gitignore`: ignores `/target` and `/bin`.

## Subfolders

- [src](src/AGENTS.md): Sources and tests.

## Notes

- `dragon-rider-store-storm-forge` extends the classes of this module.
- "RavenRoost" in test names is the renamed Ehcache provider (dependency `org.ehcache:ehcache`).
