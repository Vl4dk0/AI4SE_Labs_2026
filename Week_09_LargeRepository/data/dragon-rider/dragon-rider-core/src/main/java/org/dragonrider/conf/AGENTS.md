# dragon-rider-core/src/main/java/org/dragonrider/conf

XML configuration of features and properties.

## Files
- `XmlParser.java` - DOM parser (`parseConfigurationFile`) and exporter (`exportFeatures`, `exportProperties`, `exportAll`); tag and attribute constants.
- `XmlConfig.java` - parse result: maps of features and properties.
- `XmlParserErrorHandler.java` - rethrows errors and fatal errors, ignores warnings.
- `package-info.java` - package Javadoc.

## Notes
- Parsing uses `features`/`feature-group`/`feature` (with `flipstrategy`, `security/role`, `custom-properties`) and `properties/property` (with `fixedValues/value`). The root element name is not checked and no XSD validation is configured.
- Strategy and property classes are instantiated reflectively from class names; property `type` also accepts short aliases from `MappingUtil.mapPropertyType`.
- DOCTYPE and external entities are disabled. The `DocumentBuilder` is a shared static instance.
- `exportFeatures`/`exportProperties` return only the fragment. `exportAll` adds a `<dragonrider>` root (its header has a doubled `>`), whereas the XSDs declare `dragon-rider`.
- Export escapes only strategy parameter values; descriptions, property values and role names are written raw.
