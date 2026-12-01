# dragon-rider-test/src/test/java/org/dragonrider/test/store

Runs the contract tests on in-memory implementations and uses mocks to exercise the support classes.

## Files

- `InMemoryRelicVaultTest.java`, `InMemoryPropertyStoreTest.java`, `InMemoryEventStoreTest.java`: extend the support classes; first two add loading edge cases.
- `InMemoryFeatureCache.java`: cache contract on `InMemoryCacheManager`.
- `AbstractCacheManagerTest.java`: calls support-class tests directly for coverage; expects an `AssertionError` for one mock case.
- `MockRelicVault.java`, `MockPropertyStore.java`: stub implementations with hard-coded answers.

## Notes

- `InMemoryFeatureCache` does not match Surefire's default test name patterns.
