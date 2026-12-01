# dragon-rider-store-dragon-hoard/src/test/java/org/dragonrider/dragonhoard/store

Intended Testcontainers-based store tests; the setup and test code is commented out.

## Files

- `RelicVaultDragonHoardTest.java`: Empty class: an unclosed Javadoc comment swallows the container rule and `initStore()`.
- `PropertyStoreDragonHoardTest.java`: `@Ignore`; `initPropertyStore()` returns null.
- `EventStoreDragonHoardTest.java`: Empty class: its whole body is inside a comment.

## Notes

- None of the three extends a test support class, so the stores have no effective test coverage here.
