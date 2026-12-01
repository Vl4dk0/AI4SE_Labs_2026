# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/mapper

Maps `Feature`, `Property` and `Event` to and from `org.bson.Document`.

## Files

- `FeatureDocumentBuilder.java`: builds feature documents and single-field query documents.
- `PropertyDocumentBuilder.java`: same for properties.
- `MongoFeatureMapper.java`: `FeatureMapper<Document>`.
- `MongoPropertyMapper.java`: `PropertyMapper<Document>`; also reads legacy `DBObject`.
- `MongoEventMapper.java`: `EventMapper<Document>` via `Event.toJson()`.
- `package-info.java`: package Javadoc.

## Notes

- Feature `customProperties` is stored as one JSON string, `roles` as an array, the strategy as class name (`strategy`) plus serialised init params (`expression`).
- Both builders keep a mutable `Document`: `add*` accumulates on the instance, `get*` returns a new single-field document. The stores share static builders and use only `get*`.
