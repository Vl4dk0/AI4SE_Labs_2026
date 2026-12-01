# dragon-rider-citadel-watch

Maven jar module exposing feature management over JMX through Spring-annotated MBeans (the project calls it CITADELWATCH). The main entry point is `DRAGONRIDERMBean`, registered as `org.dragonrider.citadelwatch:type=DRAGONRIDER`.

## Files

- `pom.xml`: depends on `dragon-rider-core` and `spring-context`; `dragon-rider-test` and logging/test libraries in test scope.
- `README.md`: MBean operations and Spring XML setup for exporting it.

## Subfolders

- [src/AGENTS.md](src/AGENTS.md): Main and test sources.

## Notes

- The README is out of date: it lists `getFeatureAuthRoles` / `addAuthRoleToFeature`, while the code has `getPermissions` / `grantRoleOnFeature`. Its ObjectName and `component-scan` package (`org.dragon-rider.citadel-watch`) do not match the Java package `org.dragonrider.citadelwatch`.
