# dragon-rider-core/src/main/java/org/dragonrider/security

Authorization SPI used by `DragonRider` to filter features by permission.

## Files
- `AuthorizationsManager.java` - current user name, current user permissions, all permissions, `toJson`.
- `AbstractAuthorizationManager.java` - implements `toJson`/`toString`.
- `package-info.java` - package Javadoc.

## Notes
- No concrete implementation here; set one with `DragonRider.setAuthorizationsManager` (see e.g. `dragon-rider-security-spring`).
