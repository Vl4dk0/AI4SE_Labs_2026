# dragon-rider-citadel-watch/src/test/resources

Fixtures for `DRAGONRIDERMBeanTest`.

## Files

- `applicationContext-dragon-rider-citadel-watch-test.xml`: `MBeanExporter` with annotation-based assembler/naming, a `DragonRider` bean, component scan.
- `test-dragon-rider-citadel-watch.xml`: three features (enabled, disabled, one with roles `ROLE_USER`, `ROLE_ADMIN`).

## Notes

- The context names `org.dragon-rider.DragonRider` and scans `org.dragon-rider.citadel-watch`; neither matches the Java packages (`org.dragonrider...`).
