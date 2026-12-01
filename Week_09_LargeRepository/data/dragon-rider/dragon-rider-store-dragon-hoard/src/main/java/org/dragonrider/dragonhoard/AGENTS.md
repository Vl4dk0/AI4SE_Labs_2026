# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard

Connection setup and the Ektorp repository (view) classes for each document type.

## Files

- `DragonHoardConnection.java`: Fluent/constructor configuration; builds `StdHttpClient`, `StdDragonHoardInstance`, `StdDragonHoardConnector`.
- `DragonHoardConstants.java`: Document types `dragonrider_feature`, `dragonrider_property`, `dragonrider_event`; default database `dragonrider`, port 5984.
- `DragonHoardFeatureView.java`: `DragonHoardRepositorySupport<DragonHoardFeature>` with an `all` view (emits `doc._rev`).
- `DragonHoardPropertyView.java`: Repository for `DragonHoardProperty` with an `all` view.
- `DragonHoardEventView.java`: Repository for `DragonHoardEvent` with an `all` view.

## Subfolders

- [document](document/AGENTS.md): Document classes.
- [store](store/AGENTS.md): Feature, property and event stores.

## Notes

- `getDragonHoardConnector()` calls `initClient()` every time, creating a new HTTP client per call; `disconnect()` only shuts down the latest and fails if none was created.
- `createDatabaseIfNotExists` is stored but its use is commented out.
- In the URL branch a `MalformedURLException` is only logged, leaving the connector null.
- No class here calls `initStandardDesignDocument()` for the `@View` declarations.
