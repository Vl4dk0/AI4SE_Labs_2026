# dragon-rider-utils-json

Maven jar module that deserializes `Feature`, `Property` and `Event` from JSON and provides `String` mappers. Several store modules and the webapi modules use it.

## Files

- `pom.xml`: depends on `dragon-rider-core`, `jackson-databind`; test dependencies on `dragon-rider-test`, junit.

## Subfolders

- [src/AGENTS.md](src/AGENTS.md): Main and test sources.

## Notes

- Only parsing lives here; JSON output comes from the core objects' `toJson()`.
