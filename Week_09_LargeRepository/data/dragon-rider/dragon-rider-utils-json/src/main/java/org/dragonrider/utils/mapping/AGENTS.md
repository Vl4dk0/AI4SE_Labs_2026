# dragon-rider-utils-json/src/main/java/org/dragonrider/utils/mapping

Adapters implementing the core mapper interfaces with JSON strings.

## Files

- `JsonStringFeatureMapper.java`: `FeatureMapper<String>`.
- `JsonStringPropertyMapper.java`: `PropertyMapper<String>`.
- `JsonStringEventMapper.java`: `EventMapper<String>`.

## Notes

- `toStore` calls `toJson()` (null for null); `fromStore` delegates to the parser in `../json`.
