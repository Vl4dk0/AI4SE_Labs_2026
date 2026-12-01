# dragon-rider-webapi-gryphon-codex/src/test/resources

XML fixtures.

## Files
- `dragon-rider.xml` - features, groups and flip strategies.
- `spring-context.xml` - `DragonRider` bean backed by `RelicVaultHttp`.
- `test-WebApi-context.xml` - `DragonRider` bean with an in-memory store and a resource bean.

## Subfolders
None.

## Notes
- No Java code references the two Spring files. They and `dragon-rider.xml` use class names like `org.dragon-rider...` that are not valid Java names, and `test-WebApi-context.xml` points to a missing `test-WebApi-dragon-rider.xml`.
