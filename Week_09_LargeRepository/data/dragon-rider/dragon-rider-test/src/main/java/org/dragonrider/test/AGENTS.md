# dragon-rider-test/src/main/java/org/dragonrider/test

Root package of the test kit.

## Files

- `AssertDragonRider.java`: fluent `assertThat...` checks on a `DragonRider`; `setPause` delays after each assertion.
- `TestsDragonRiderConstants.java`: shared dataset ids (`first`..`forth`, `AwesomeFeature`, `GRP0`, `GRP1`, roles), 5 expected features, `TEST_FEATURES_FILE`.
- `package-info.java`: package Javadoc.

## Subfolders

- [audit/AGENTS.md](audit/AGENTS.md): Event repository contract test.
- [cache/AGENTS.md](cache/AGENTS.md): Cache manager contract test.
- [propertystore/AGENTS.md](propertystore/AGENTS.md): Property store contract test.
- [security/AGENTS.md](security/AGENTS.md): Test authorization manager.
- [store/AGENTS.md](store/AGENTS.md): Feature store contract test.

## Notes

- `TEST_FEATURES_FILE` is `test-dragonrider-features.xml`, but the shipped resource is `test-dragon-rider-features.xml`; no file with the former name exists in the repo.
