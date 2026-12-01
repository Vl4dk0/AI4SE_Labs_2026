# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo

Base package `org.dragonrider.mongo`.

## Files

- `ShamanScrollConstants.java`: default database `dragonrider`, collections `dragonrider_feature`, `dragonrider_property`, `dragonrider_event`, and document field names.

## Subfolders

- [mapper](mapper/AGENTS.md): Conversion between domain objects and BSON documents.
- [store](store/AGENTS.md): Mongo implementations of the store interfaces.

## Notes

- Features are keyed by `_id` (the uid); properties are looked up by the `name` field.
