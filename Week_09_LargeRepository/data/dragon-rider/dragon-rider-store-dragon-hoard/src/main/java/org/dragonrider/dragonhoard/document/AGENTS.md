# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/document

CouchDB document beans. Each holds a `type` discriminator and the domain object serialized as a JSON string.

## Files

- `DragonHoardFeature.java`: `extends DragonHoardDocument`; fields `type`, `feature`.
- `DragonHoardProperty.java`: Fields `type`, `property`.
- `DragonHoardEvent.java`: Fields `type`, `event`.
