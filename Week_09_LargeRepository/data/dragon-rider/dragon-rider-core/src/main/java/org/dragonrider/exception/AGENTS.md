# dragon-rider-core/src/main/java/org/dragonrider/exception

Unchecked exceptions of the framework (all extend `RuntimeException`).

## Files
- `FeatureAccessException.java` - feature storage failure (also thrown by `JdbcUtils` and strategy instantiation).
- `PropertyAccessException.java` - property storage failure.
- `AuditAccessException.java` - audit storage failure.
- `FeatureNotFoundException.java` - unknown feature uid.
- `FeatureAlreadyExistException.java` - duplicate feature uid.
- `PropertyNotFoundException.java` - unknown property name.
- `PropertyAlreadyExistException.java` - duplicate property name.
- `GroupNotFoundException.java` - unknown group.
- `InvalidPropertyTypeException.java` - value cannot be converted to the property type.
- `package-info.java` - package Javadoc.
