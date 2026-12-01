# dragon-rider-core/src/main/java/org/dragonrider/property

Typed property model: `Property<T>` and its concrete types.

## Files
- `Property.java` - abstract base: name, description, type (class name), value, fixed values, `readOnly`; abstract `fromString`; `asString`, `toJson`.
- `BasePropertyBean.java` - all-string bean form of a property.
- `EstateScroll.java` - `String` property, the default type.
- `PropertyBoolean.java`, `PropertyByte.java`, `PropertyShort.java`, `PropertyInt.java`, `PropertyLong.java`, `PropertyFloat.java`, `PropertyDouble.java`, `PropertyBigInteger.java`, `PropertyBigDecimal.java` - boolean and numeric types.
- `PropertyDate.java` (`yyyy-MM-dd HH:mm:ss`), `PropertyCalendar.java` (`yyyy-MM-dd HH:mm`) - legacy date types.
- `PropertyInstant.java` (UTC by default), `PropertyLocalDateTime.java` - `java.time` types, `yyyy-MM-dd HH:mm:ss.SSS`.
- `PropertyClass.java` - `Class<?>` by name.
- `PropertyLogLevel.java` - enum `LogLevel` TRACE..FATAL.
- `package-info.java` - package Javadoc.

## Subfolders
- [`multi/AGENTS.md`](multi/AGENTS.md) - abstract list, set and map properties.
- [`store/AGENTS.md`](store/AGENTS.md) - property store interface and implementations.
- [`util/AGENTS.md`](util/AGENTS.md) - factory and JSON bean.

## Notes
- A new type needs a public `(String name, String value)` constructor, because `PropertyFactory` and `XmlParser` create properties reflectively.
- `PropertyByte.fromString` returns the first byte of the text (`"1"` gives 49) while `asString` prints the number, so values do not round-trip.
- `PropertyBoolean.fromString` accepts `true` in any case but `false` only in lower case.
- The date types share static `SimpleDateFormat` instances (not thread-safe).
