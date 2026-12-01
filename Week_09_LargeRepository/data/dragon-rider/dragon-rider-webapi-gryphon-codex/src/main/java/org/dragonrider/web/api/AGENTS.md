# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api

The Jersey `ResourceConfig` that exposes the resources of `dragon-rider-webapi`.

## Files
- `DragonRiderApiApplicationGryphonCodex.java` - abstract application: scans the resources package, binds `DragonRider` (`DragonRiderBinder`), registers event listeners, enables filters per `ApiConfig` (`isAutorize` implies authentication; `isAuthenticate` alone), and Swagger when `isDocumentation` (base path `/<webContext>/api`).
- `package-info.java` - package declaration.

## Subfolders
- [filter/AGENTS.md](filter/AGENTS.md) - API key filter and event listeners.
- [security/AGENTS.md](security/AGENTS.md) - authentication and authorization.
- [utils/AGENTS.md](utils/AGENTS.md) - client helpers.

## Notes
- `init()` runs from the constructor, so `getWebApiConfiguration()` is called before subclass fields are assigned, and again later by the binder.
