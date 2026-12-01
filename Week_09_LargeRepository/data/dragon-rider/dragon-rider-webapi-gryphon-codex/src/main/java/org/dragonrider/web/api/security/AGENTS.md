# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/security

Server-side authentication, authorization and the bridge to core's authorizations manager.

## Files
- `DragonRiderAuthenticationFilter.java` - reads header `Authorization`: `apiKey=<key>` or HTTP Basic, checked against `ApiConfig`; sets a `DragonRiderSecurityContext`; 401 otherwise. GET of `application.wadl` is exempt.
- `DragonRiderAuthorizationFilter.java` - applies `@DenyAll`, `@PermitAll`, `@RolesAllowed`.
- `DRAGONRIDERSecurityContextAuthenticationManager.java` - `AbstractAuthorizationManager` taking current user and roles from `DRAGONRIDERSecurityContextHolder`.

## Subfolders
None.

## Notes
- Authorization only triggers when the method itself has `@RolesAllowed`. Methods covered only by a class annotation (e.g. `RelicVaultResource` `/clear`, `/createSchema`) are open to any authenticated user.
- Class and method roles are merged (any one suffices), so on `GroupResource` a `READ` role can enable/disable a group.
- `listAllPermissions()` adds into the config's own sets and always returns an empty set.
- A rejected API key is echoed in the 401 body and in the error log.
- Filter configuration is held in static fields.
