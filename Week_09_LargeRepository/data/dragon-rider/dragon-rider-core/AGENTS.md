# dragon-rider-core

Core library of the project (artifact `dragon-rider-core`, jar): feature toggles and typed properties, their stores (in-memory, JDBC, key/value base classes), cache and audit proxies, toggle strategies and XML configuration.

## Files
- `pom.xml` - child of `dragon-rider-parent`; declares only test-scoped dependencies (JUnit, HSQLDB, commons-dbcp, mockito, spring-jdbc, jackson-databind).
- `.gitignore` - ignores `/target`.

## Subfolders
- [`src/AGENTS.md`](src/AGENTS.md) - production code, tests and license header template.

## Notes
- Main entry point is class `org.dragonrider.DragonRider` (`src/main/java/org/dragonrider/DragonRider.java`).
- Core contracts: `RelicVault` (features), `PropertyStore` (properties), `EventRepository` (audit), `ToggleDoctrine` (strategy), `DRAGONRIDERCacheManager` (cache), `AuthorizationsManager` (security).
- Other modules build on these contracts, e.g. `dragon-rider-store-council-seal` uses `KeyValueDriver`/`KeyValueRelicVault`.
