# dragon-rider-store-sorceress-chronicle/src/test/java/org/dragonrider/sorceresschronicle

Tests against an embedded Cassandra on port 9142.

## Files

- `RelicVaultSorceressChronicleTest.java`: feature store suite.
- `PropertyStoreSorceressChronicleTest.java`: property store suite.
- `EventRepositorySorceressChronicleTest.java`: event repository suite.
- `SorceressChronicleTest.java`: constants, mapper, query builder and connection cases.

## Notes

- Every test class is `@Ignore`d.
- Fixtures are requested as `dragonrider.xml` / `test-dragonrider-features.xml`, not matching the local `dragon-rider.xml`.
