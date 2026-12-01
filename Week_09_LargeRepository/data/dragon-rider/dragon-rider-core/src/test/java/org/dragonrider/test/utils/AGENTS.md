# dragon-rider-core/src/test/java/org/dragonrider/test/utils

Tests for utilities and exceptions, plus JDBC test helpers.

## Files
- `ExceptionsTest.java` - exception classes and rejection handler.
- `FeatureJsonMarshallTest.java` - feature JSON; some methods are `@Ignore`d.
- `GenerationUtilTest.java` - `GeneratorUtils`.
- `IOUtilsTest.java` - host name resolution.
- `MappingUtilsTest.java` - `MappingUtil`.
- `UtilTest.java` - `Util`.
- `JdbcTestHelper.java` - pooled in-memory HSQLDB `DataSource` and schema initialisation from relative script paths.
- `SqlScriptRunner.java` - runs SQL script files.
