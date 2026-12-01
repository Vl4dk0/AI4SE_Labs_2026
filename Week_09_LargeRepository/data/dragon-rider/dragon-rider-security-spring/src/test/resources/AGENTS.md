# dragon-rider-security-spring/src/test/resources

Test configuration.

## Files

- `applicationContext-dragon-rider-security.xml`: `DragonRider` with in-memory store and this manager.
- `test-dragon-rider-security-spring.xml`: features `first` (`ROLE_USER`) and `third` (roles `X`, `Y`).
- `logback.xml`: console logging at WARN.

## Notes

- The context sets property `store` (the `DragonRider` setter is `setRelicVault`) and uses `org.dragon-rider...` class names.
