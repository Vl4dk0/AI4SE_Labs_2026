# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/store

The three repository implementations.

## Files

- `RelicVaultMongo.java`: extends `AbstractRelicVault`; updates use `$set`, `$addToSet`, `$pull`.
- `PropertyStoreMongo.java`: extends `AbstractPropertyStore`.
- `EventRepositoryMongo.java`: extends `AbstractEventRepository`; only `saveEvent` writes.
- `package-info.java`: package Javadoc.

## Notes

- `EventRepositoryMongo` query methods return empty objects, `getEventByUUID` returns `null`, purge methods do nothing.
- `removeFromGroup` sets `groupname` to an empty string; `readAllGroups` filters `null` and empty.
- `createSchema()` needs a `MongoClient`; instances built from a `MongoDatabase` or `MongoCollection` may have none.
- `PropertyStoreMongo.updateProperty(Property)` is delete then create.
