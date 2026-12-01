# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward

Tests of `FeatureAdvisor` with JDK and CGLIB proxies, plus scenario packages.

## Files

- `FeatureAdvisorTest.java`: alter bean, invocation exceptions, constants; `alterClazz` cases are `@Ignore`d.
- `FeatureAdvisorBisTest.java`: only an `@Ignore`d test.

## Subfolders

- [cglib/AGENTS.md](cglib/AGENTS.md): CGLIB proxy variant.
- [tag/AGENTS.md](tag/AGENTS.md): XML namespace tag tests.
- [test/AGENTS.md](test/AGENTS.md): Fixture services and scenario tests.
