# dragon-rider-test/src/main/java/org/dragonrider/test/audit

Contract test for `EventRepository` implementations.

## Files

- `EventRepositoryTestSupport.java`: abstract; covers saving, audit trail, hit counts, charts, search, lookup by UUID, purge. Subclasses implement `initRepository()`.

## Notes

- Tests rely on `Thread.sleep` and time windows.
