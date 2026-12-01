# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources

JAX-RS resources. `DragonRider`, `UriInfo` and `SecurityContext` are injected with `@Context` through `AbstractResource`.

## Files
- `AbstractResource.java` - injections plus `getRelicVault`, `getPropertyStore`, `getRepo`.
- `DragonRiderResource.java` - `/dragonrider`: GET status; GET `/security`; GET and POST (form parameters) `/check/{uid}` returning text true/false.
- `RelicVaultResource.java` - `/dragonrider/store`: GET; GET `/features`, `/groups`; POST `/clear`, `/createSchema`; GET/POST `/cache`.
- `FeatureResource.java` - `/dragonrider/store/features/{uid}`: GET, PUT (upsert, 201/204), DELETE; POST `/enable`, `/disable`, `/grantrole/{role}`, `/removerole/{role}`, `/addGroup/{groupName}`, `/removeGroup/{groupName}`.
- `GroupResource.java` - `/dragonrider/store/groups/{groupName}`: GET features; POST `/enable`, `/disable`.
- `PropertyStoreResource.java` - `/dragonrider/propertyStore`: GET; GET `/properties`; POST `/clear`, `/createSchema`; GET/POST `/cache`.
- `PropertyResource.java` - `/dragonrider/propertyStore/properties/{name}`: GET, PUT, DELETE; POST `/update`.
- `MonitoringResource.java` - `/dragonrider/monitoring`: GET (`start`, `end`); GET `/{uid}`.
- `RuntimeExceptionMapper.java` - not found 404, already exists 409, access exception 503, `WebApplicationException` kept, else 500.
- `package-info.java` - package declaration.

## Subfolders
- [domain/AGENTS.md](domain/AGENTS.md) - JSON beans.

## Notes
- Role annotations: classes use `READ` or `WRITE`; see the gryphon-codex authorization filter for how they are (and are not) enforced.
- `MonitoringResource.getFeatureMonitoring` never queries the repository: `getEventsPie()` is null, so the hit-count loop throws `NullPointerException`.
- `PropertyResource.operationUpdate` binds the new value to `@PathParam("groupName")`, which the path `/update` does not define, so it is always null.
- `PropertyStoreResource` GET `/cache` builds `CacheApiBean` from the feature store, not the property store.
- Property delete/update report a missing property with `FeatureNotFoundException`.
