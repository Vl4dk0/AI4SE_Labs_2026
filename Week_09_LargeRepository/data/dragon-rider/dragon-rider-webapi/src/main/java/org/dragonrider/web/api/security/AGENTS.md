# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/security

Security context types shared with the server-side filters.

## Files
- `DragonRiderSecurityContext.java` - JAX-RS `SecurityContext` holding user name, scheme (`BASIC`/`APIKEY`) and roles; `isSecure()` is always true.
- `DRAGONRIDERSecurityContextHolder.java` - `ThreadLocal` holder of the current `SecurityContext`.
- `package-info.java` - package declaration.

## Subfolders
None.

## Notes
- The holder is set only in `DragonRiderResource.check`/`checkPOST` and is never cleared.
