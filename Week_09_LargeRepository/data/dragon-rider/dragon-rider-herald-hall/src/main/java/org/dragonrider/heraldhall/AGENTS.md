# dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall

The console application: read loop, command dispatch, option definitions and table rendering.

## Files

- `MainHeraldHall.java`: `main`; prints the banner, builds the processor from `dragonrider-heraldhall-config.xml`, loops over `System.in`.
- `DragonRiderHeraldHallProcessor.java`: `evaluate(line)` dispatches to not-connected commands (`help`, `ls`/`list`, `connect`, `exit`) or connected ones (`features`, `properties`, `conf`, `enable`, `disable`, `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`, `grant`, `revoke`, `enableAudit`, `disableAudit`, `update`, `quit`, `exit`). `parseSpringContext` collects every `DragonRider` bean as an environment and the optional `AUTHORIZED_USERS` map.
- `DragonRiderHeraldHallOptions.java`: commons-cli `Options` per command.
- `DragonRiderHeraldHallDisplay.java`: banner, prompt, help, and tables for environments, configuration, features, properties.
- `package-info.java`: package Javadoc.

## Subfolders

- [ansi/AGENTS.md](ansi/AGENTS.md): ANSI colored terminal output.
- [util/AGENTS.md](util/AGENTS.md): Operating system detection.

## Notes

- To add a command: dispatch branch in the processor, options in `DragonRiderHeraldHallOptions`, help line in `DragonRiderHeraldHallDisplay`.
- Without an `AUTHORIZED_USERS` bean, `connect` needs no credentials.
- `addToGroup`/`removeFromGroup` share `processCommandAddGroup`; `grant`/`revoke` share `processCommandGrant`. In `removeFromGroup` the two warning messages are swapped.
- `displayEnvironments` checks `fs != null` before using the property store `ps`, so an environment without one causes a NullPointerException.
- `MainHeraldHall` does not handle `readLine()` returning null (end of input).
- The config name it loads differs from the only copy found, `src/test/resources/dragon-rider-herald-hall-config.xml`.
