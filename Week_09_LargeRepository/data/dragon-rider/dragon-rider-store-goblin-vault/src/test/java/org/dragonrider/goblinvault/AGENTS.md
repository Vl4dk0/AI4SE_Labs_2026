# dragon-rider-store-goblin-vault/src/test/java/org/dragonrider/goblinvault

Contract tests that expect HBase/ZooKeeper at host `goblinvault`, port 2181.

## Files

- `RelicVaultGoblinVaultTest.java`: `@Ignore`; `RelicVaultTestSupport`.
- `PropertyStoreGoblinVaultTest.java`: `@Ignore`; `PropertyStoreTestSupport` plus `testCreateSchema`.
- `EventRepositoryGoblinVaultTest.java`: `@Ignore`; `EventRepositoryTestSupport`.

## Notes

- Feature and property tests load `dragonrider.xml`; the module's fixture is named `dragon-rider.xml`.
