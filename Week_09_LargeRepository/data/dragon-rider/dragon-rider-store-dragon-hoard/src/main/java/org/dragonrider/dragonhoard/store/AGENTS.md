# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/store

Store implementations on top of the view classes.

## Files

- `RelicVaultDragonHoard.java`: `extends AbstractRelicVault`; document `_id` is the feature uid; group operations filter all features in memory.
- `PropertyStoreDragonHoard.java`: `extends AbstractPropertyStore`; looks a property up by scanning all documents and parsing their JSON.
- `EventStoreDragonHoard.java`: `extends AbstractEventRepository`; only `saveEvent` and `getEventByUUID` do real work (`_id` is the event uuid).

## Notes

- All hit-count, search, history, audit-trail and purge methods of `EventStoreDragonHoard` are "Not implemented": they return empty results or do nothing.
- `createSchema()` is a no-op in all three.
- `getEvent` throws `DocumentNotFoundException` when absent, so the null check in `getEventByUUID` does not cover a missing event.
- `getFeatures()` returns null on `DragonHoardException`, which callers such as `readAll()` do not check.
- `setDragonHoardConnector(DragonHoardConnection)` setters replace the connection object only, not the `DragonHoardConnector` field.
