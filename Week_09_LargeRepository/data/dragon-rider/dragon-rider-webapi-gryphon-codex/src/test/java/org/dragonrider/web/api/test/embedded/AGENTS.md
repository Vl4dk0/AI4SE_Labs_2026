# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/embedded

Smoke test on a hand-built Grizzly server (port 3388).

## Files
- `AbstractEmbeddedGrizzlyIntegrationTest.java` - deploys a Jersey `ServletContainer` with the sample application.
- `DRAGONRIDERIntegrationTest.java` - GET `/dragonrider`.

## Subfolders
None.

## Notes
- The test asserts nothing. `SampleDragonRiderJersey2Application` has no no-argument constructor although it is passed to the container by class name.
