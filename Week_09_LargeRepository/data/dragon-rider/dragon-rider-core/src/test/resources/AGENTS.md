# dragon-rider-core/src/test/resources

Fixtures for the tests.

## Files
- `dragon-rider.xml` - standard data set.
- `dragon-rider-parser-all.xml`, `dragon-rider-parser-features.xml`, `dragon-rider-parser-properties.xml` - parser inputs with both, features only, properties only.
- `test-featureXmlParserTest-ok.xml`, `test-featureXmlParserTest-import-export.xml`, `test-featureXmlParserTest-ko-enablerequired.xml`, `test-featureXmlParserTest-ko-uidrequired.xml` - valid, round-trip and invalid parser cases.
- `test-feature-ko1.xml` to `test-feature-ko7.xml` - invalid feature definitions.
- `test-property1.xml` to `test-property5.xml` - property parsing cases.
- `test-clientFilterStrategy.xml`, `test-serverFilterStrategy.xml`, `test-ponderationStrategy-ok.xml`, `test-ponderationStrategy-ko.xml`, `test-releaseDateStrategyTest-ok.xml`, `test-strategy-officehour.xml`, `test-expressionFlipStategy-ok.xml` - strategy configurations.
- `ff-store.sql` - JDBC seed data; `ff-invalidstore.sql` - variant with an unknown strategy class.
- `ddl-prefix-schema.sql`, `ddl-prefix-data.sql` - tables named `T_DRAGONRIDER_*_01` and their data.
- `named-schema-ddl.sql`, `schemanamed-ff-store.sql` - tables and data in DB schema `DRAGONRIDER`.
- `applicationContext.xml` - Spring wiring sample; no core Java test references it.
- `logback.xml` - console logging.

## Notes
- Class names here are written as `org.dragon-rider.*`, unlike the Java package `org.dragonrider`.
- `applicationContext.xml` also names classes with no source in this module (e.g. `RelicVaultCacheProxy`).
