# dragon-rider-webapi-gryphon-codex

Jersey 2 (JAX-RS 2.0) packaging of the REST API with authentication, authorization and Swagger, plus HTTP client implementations of the feature and property stores.

## Files
- `pom.xml` - depends on `dragon-rider-webapi` (without `jsr311-api`), Jersey 2, Jackson, Grizzly, Swagger; `dragon-rider-test` for tests; enables surefire.

## Subfolders
- [src/AGENTS.md](src/AGENTS.md) - code and tests.

## Notes
- Entry point: subclass `DragonRiderApiApplicationGryphonCodex` and implement `getWebApiConfiguration()` returning an `ApiConfig` (`ApiConfig`/`ApiConfigBuilder` are in `dragon-rider-core`).
