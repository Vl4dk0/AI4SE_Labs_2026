# dragon-rider-store-dragon-hoard

**Backing technology: Apache CouchDB**, accessed with the Ektorp client (`org.ektorp` imports; `lightcouch` is also a dependency, used for an exception type). Stores features, properties and audit events as typed JSON documents.

## Files

- `pom.xml`: Depends on `dragon-rider-core`, `dragon-rider-utils-json`, Ektorp, `lightcouch`, Lombok, `commons-codec`; `testcontainers` for tests.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Implements the core abstractions for `RelicVault`, `PropertyStore` and event repository.
- The tests in this module are effectively empty (bodies commented out).
