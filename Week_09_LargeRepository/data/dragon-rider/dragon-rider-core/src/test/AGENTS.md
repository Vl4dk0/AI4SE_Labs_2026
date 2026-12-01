# dragon-rider-core/src/test

Tests of the core module.

## Subfolders
- [`java/org/dragonrider/AGENTS.md`](java/org/dragonrider/AGENTS.md) - JUnit tests and experimental code.
- [`resources/AGENTS.md`](resources/AGENTS.md) - XML and SQL fixtures.

## Notes
- JDBC tests use embedded or in-memory HSQLDB; no external services are configured.
- The parent `pom.xml` sets surefire `skip` to true by default and overrides it in executions/profiles; check there if tests do not run.
- Many Java tests load `dragonrider.xml` / `dragonrider-parser-*.xml`, while the files in `resources` are named `dragon-rider*.xml`.
- Fixtures name classes as `org.dragon-rider.*`, which is not the Java package `org.dragonrider` (not a legal package name).
