# dragon-rider-utils-json/src/main/java/org/dragonrider/utils/json

Jackson parsing of domain objects.

## Files

- `FeatureJsonParser.java`: `parseFeature`, `parseFeatureArray`, `parsePermissions`, `parseFlipStrategy(AsJson)` (instantiated via `MappingUtil.instanceToggleDoctrine`), `featureArrayToJson`.
- `PropertyJsonParser.java`: `parseProperty`, `parsePropertyArray`, `parsePropertyMap`.
- `EventJsonParser.java`: `parseEvent`, `parseEventArray`, `eventArrayToJson`; unknown keys become custom keys.
- `DragonRiderCustomObjectMapper.java`: holds a lenient `ObjectMapper` (date format `dd/MM/yyyy`) in a protected field.
- `package-info.java`: package Javadoc.

## Notes

- The parsers use their own default `ObjectMapper`, not `DragonRiderCustomObjectMapper`.
- Null or empty input returns null for array and property parsers; invalid JSON raises `IllegalArgumentException`.
- `parseProperty` uses `String.valueOf`, so an absent field becomes the text "null".
- `EventJsonParser` casts `timestamp` to `Long`; a missing value or one Jackson reads as `Integer` is not handled as `duration` is.
- Core `Feature.toJson()` and `PropertyJsonBean.asJson()` concatenate strings without visible escaping of values.
