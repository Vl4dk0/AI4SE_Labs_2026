# dragon-rider-core/src/main/java/org/dragonrider/property/util

Helpers for creating and serializing properties.

## Files
- `PropertyFactory.java` - creates a `Property` from a Java value (type inferred) or from class name, string value, description and fixed values.
- `PropertyJsonBean.java` - `BasePropertyBean` view of a property; `asJson`, `asProperty`.
- `package-info.java` - package Javadoc.

## Notes
- Arrays and collections passed as values become a comma-joined `EstateScroll`.
- Creation failures are wrapped in `IllegalArgumentException`.
