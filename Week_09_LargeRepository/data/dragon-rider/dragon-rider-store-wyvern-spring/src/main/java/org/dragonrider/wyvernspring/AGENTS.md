# dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring

Elasticsearch access layer; stores are in `store`.

## Files

- `WyvernSpringConnection.java`: creates the client for a mode; `execute` / `search` wrap Jest calls in `FeatureAccessException`.
- `WyvernSpringConnectionMode.java`: `NATIVE_HERALDHALLENT`, `TRANSPORT_HERALDHALLENT`, `JEST_HERALDHALLENT`.
- `WyvernSpringConstants.java`: document types `feature`, `property`, `event`.
- `WyvernSpringQueryBuilder.java`: all Jest requests, including lookup of the technical `_id` by uid, name or uuid.
- `FeatureConverter.java`, `PropertyConverter.java`: Gson serializers and deserializers.

## Subfolders

- [store](store/AGENTS.md): Elasticsearch stores.

## Notes

- Constructing a connection in Jest or native mode deletes the index if it exists and recreates it (existing data is lost). `IOException` there is swallowed.
- Native and transport modes set only `esClient`; the stores use `jestClient`, so only Jest mode works with them.
- `queryReadAllProperties(totalCount)` uses type `feature` instead of `property`.
- `addOptionalFilters` combines several values of one filter with `must` (AND); event searches are capped at 100.
