# dragon-rider-webapi/src/main/java/org/dragonrider/web/api

Package `org.dragonrider.web.api`: JSON and Swagger setup shared by JAX-RS implementations.

## Files
- `DragonRiderJacksonMapper.java` - `@Provider` `ContextResolver<ObjectMapper>` extending `DragonRiderCustomObjectMapper`.
- `DragonRiderSwaggerConfiguration.java` - static Swagger `BeanConfig` for the resources package.
- `package-info.java` - package declaration.

## Subfolders
- [resources/AGENTS.md](resources/AGENTS.md) - REST endpoints.
- [security/AGENTS.md](security/AGENTS.md) - security context classes.

## Notes
- `DragonRiderSwaggerConfiguration` is not referenced; the gryphon-codex application builds its own `BeanConfig`.
