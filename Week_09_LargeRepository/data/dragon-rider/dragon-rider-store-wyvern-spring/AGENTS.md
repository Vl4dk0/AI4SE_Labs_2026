# dragon-rider-store-wyvern-spring

**Technology: Elasticsearch (Jest HTTP client `io.searchbox:jest`, plus the `elasticsearch` library for queries); despite the module name, Spring is not used in production code.** Feature store, property store and event repository in one index.

## Files

- `pom.xml`: depends on `dragon-rider-core`, `elasticsearch`, `jest`, `httpclient`, `gson`; `spring-data-elasticsearch` for tests only.

## Subfolders

- [src](src/AGENTS.md): Sources and tests.
