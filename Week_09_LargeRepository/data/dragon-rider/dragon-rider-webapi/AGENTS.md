# dragon-rider-webapi

Container-neutral JAX-RS REST API: resource classes, JSON beans and security context. It does not start a server; `dragon-rider-webapi-gryphon-codex` assembles it into a Jersey 2 application.

## Files
- `pom.xml` - depends on `dragon-rider-core`, `dragon-rider-utils-json`, Swagger, Jackson annotations; `jsr311-api` is optional.

## Subfolders
- [src/main/java/org/dragonrider/web/api/AGENTS.md](src/main/java/org/dragonrider/web/api/AGENTS.md) - all the code.

## Notes
- All resources are under `/dragonrider`. Path segment and role constants come from `DragonRiderWebConstants` in `dragon-rider-core`.
