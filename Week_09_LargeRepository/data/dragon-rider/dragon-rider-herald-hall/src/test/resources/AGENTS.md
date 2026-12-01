# dragon-rider-herald-hall/src/test/resources

Sample configuration for running and testing the console.

## Files

- `dragon-rider-herald-hall-config.xml`: environments `dev` and `int`, plus the `AUTHORIZED_USERS` map (sample credentials, not repeated here).
- `dragon-rider-herald-hall-features.xml`: sample features (groups `GRP0`, `GRP1`) and properties.
- `main.cmd`: Windows start script needing `JAVA_HOME` and `DRAGONRIDER_HOME`.

## Notes

- XML class names use `org.dragon-rider...` rather than `org.dragonrider...`; the `int` bean sets `relic-vault`, while `DragonRider`'s setter is `setRelicVault`.
- `main.cmd` hard-codes 1.4 jar versions (the module parent is 1.8.3).
