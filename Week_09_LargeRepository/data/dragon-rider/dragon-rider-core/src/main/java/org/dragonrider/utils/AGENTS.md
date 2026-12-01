# dragon-rider-core/src/main/java/org/dragonrider/utils

Static helper classes used across the module.

## Files
- `Util.java` - assertions, string/collection helpers, color gradients for charts.
- `MappingUtil.java` - property type aliases, `k=v&...` map encoding, strategy instantiation (optional custom `ClassLoader`).
- `JsonUtils.java` - hand-written JSON fragments.
- `JdbcUtils.java` - table existence, update execution, statement building, close and rollback.
- `GeneratorUtils.java` - generates a `DragonRiderConstants` Java interface from the current features, groups and properties.
- `IOUtil.java` - resolves the local host name.
- `TimeUtils.java` - today's and tomorrow's midnight in millis (milliseconds not zeroed).
- `OptionalEx.java` - `ifPresent(...).orElse(...)` for `Optional`.
- `package-info.java` - package Javadoc.

## Notes
- `JsonUtils` does not escape strings.
- `generateRGBGradient` builds colors with `Integer.toHexString` without zero padding, which can yield short color codes.
- `GeneratorUtils` formats its timestamp with `DD` (day of year).
- `Util.join` asserts but then ignores its delimiter argument and always uses `,`.
