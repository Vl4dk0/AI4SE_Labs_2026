# dragon-rider-security-spring/src/main/java/org/dragonrider/security

Implementation of the core authorization manager on `SecurityContextHolder`.

## Files

- `SpringSecurityAuthorisationManager.java`: extends `AbstractAuthorizationManager`; `getCurrentUserPermissions()` returns granted authorities (empty for anonymous), `getCurrentUserName()` returns the name or `anonymous`.
- `package-info.java`: package Javadoc.

## Notes

- `listAllPermissions()` returns only the current user's authorities.
- With no `Authentication` in the context (null), both getters throw NullPointerException: null passes the `instanceof AnonymousAuthenticationToken` check.
