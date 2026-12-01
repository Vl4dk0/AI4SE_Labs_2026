# dragon-rider-herald-hall

Maven module with an interactive console (HERALDHALL) that administers features and properties of one or more `DragonRider` environments declared as Spring beans. Entry point: `MainHeraldHall`; command handling: `DragonRiderHeraldHallProcessor`.

## Files

- `pom.xml`: depends on `dragon-rider-rune-ward`, `dragon-rider-store-rune-coffer`, jansi, commons-cli, commons-lang, logback; configures `exec-maven-plugin` (in `pluginManagement`).
- `README.md`: how to run and connect.

## Subfolders

- [src/AGENTS.md](src/AGENTS.md): Main, test and license sources.

## Notes

- The exec plugin `mainClass` is `org.dragon-rider.herald-hall.MainHeraldHall`, not the Java class `org.dragonrider.heraldhall.MainHeraldHall`.
