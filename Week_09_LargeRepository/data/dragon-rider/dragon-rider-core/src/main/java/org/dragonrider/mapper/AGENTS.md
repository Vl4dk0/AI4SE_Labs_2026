# dragon-rider-core/src/main/java/org/dragonrider/mapper

Interfaces for converting beans to and from a storage representation.

## Files
- `Mapper.java` - `toStore(bean)` / `fromStore(storeObject)`.
- `FeatureMapper.java` - `Mapper` for `Feature`.
- `PropertyMapper.java` - `Mapper` for `Property<?>`.
- `EventMapper.java` - `Mapper` for `Event`.
- `package-info.java` - package Javadoc.

## Notes
- Used by the `store/kv` base classes. The JDBC mappers (`JdbcFeatureMapper`, `JdbcEventMapper`, `JdbcPropertyMapper`) do not implement these interfaces.
