# dragon-rider-test

Maven jar module of reusable test support shipped in `src/main`: abstract contract tests for feature, property, event stores and caches, plus assertion helpers. Store and other modules extend these classes.

## Files

- `pom.xml`: depends on `dragon-rider-core`, junit, logging at compile scope; hsqldb, mockito, spring-jdbc in test scope.
- `.gitignore`: ignores `/bin`.

## Subfolders

- [src/AGENTS.md](src/AGENTS.md): Test kit and its own tests.

## Notes

- To test a new implementation, extend `RelicVaultTestSupport` (`initStore`), `PropertyStoreTestSupport` (`initPropertyStore`), `EventRepositoryTestSupport` (`initRepository`) or `AbstractCacheManagerJUnitTest` (`getCacheManager`).
