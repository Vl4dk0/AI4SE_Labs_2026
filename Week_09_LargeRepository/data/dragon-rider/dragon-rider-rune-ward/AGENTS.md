# dragon-rider-rune-ward

Maven jar module with the Spring integration of DragonRider. Entry points: the `@Flip` annotation (AOP method flipping), `@DRAGONRIDERFeature` / `@DRAGONRIDERProperty` (field injection), the XML namespace handler, and `@dragonriderProperty{}` placeholders.

## Files

- `pom.xml`: depends on `dragon-rider-core`, `slf4j-api`, `spring-context`; `spring-test`, `spring-aspects`, `dragon-rider-test` in test scope.
- `.gitignore`: ignores `/target/`.

## Subfolders

- [src/AGENTS.md](src/AGENTS.md): Main and test sources.

## Notes

- `dragon-rider-herald-hall` depends on this module.
