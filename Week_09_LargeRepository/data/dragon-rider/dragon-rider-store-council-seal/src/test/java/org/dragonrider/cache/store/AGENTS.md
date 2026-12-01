# dragon-rider-store-council-seal/src/test/java/org/dragonrider/cache/store

Contract tests that start an embedded Consul on HTTP port 8800.

## Files

- `RelicVaultCouncilSealEmbeddedTest.java`: `@Ignore`; `RelicVaultTestSupport` against embedded Consul.
- `PropertyStoreCouncilSealEmbeddedTest.java`: `@Ignore`; `PropertyStoreTestSupport` against embedded Consul.

## Subfolders

- [it](it/AGENTS.md): Tests against a running Consul.

## Notes

- They import `com.pszymczyk.councilseal.*`, while the POM dependency is `com.pszymczyk.consul:embedded-consul`; check that the import resolves before relying on these tests.
- They load `dragonrider.xml`; the module's fixture is named `dragon-rider.xml`.
