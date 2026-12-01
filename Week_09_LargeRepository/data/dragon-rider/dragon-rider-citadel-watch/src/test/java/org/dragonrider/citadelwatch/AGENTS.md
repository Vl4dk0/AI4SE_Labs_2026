# dragon-rider-citadel-watch/src/test/java/org/dragonrider/citadelwatch

Tests of `DRAGONRIDERMBean` through a real JMX connector.

## Files

- `DRAGONRIDERMBeanTest.java`: Spring test that starts a connector server and invokes attributes and operations by ObjectName.
- `SampleCITADELWATCH.java`: `main` method containing only commented-out notes.

## Subfolders

- [client/AGENTS.md](client/AGENTS.md): Client placeholder tests.

## Notes

- The test loads `applicationContext-dragonrider-citadelwatch-test.xml`, but the resource is named `applicationContext-dragon-rider-citadel-watch-test.xml`. Feature ids also differ (`citadelwatch...` here, `citadel-watch...` in the fixture).
- `should_retrieve_features_status` asserts the "Enabled" feature is false and the "Disabled" one true, the opposite of the fixture.
