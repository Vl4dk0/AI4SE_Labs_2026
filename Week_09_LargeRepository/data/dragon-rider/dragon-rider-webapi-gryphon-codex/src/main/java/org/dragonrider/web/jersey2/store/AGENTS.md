# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/jersey2/store

Store implementations that call a remote Dragon Rider REST API.

## Files
- `RelicVaultHttp.java` - `AbstractRelicVault` over `{url}/store/features` and `{url}/store/groups`; maps HTTP statuses to feature/group exceptions.
- `PropertyStoreHttp.java` - `AbstractPropertyStore` over `{url}/propertyStore/...`; parses with `PropertyJsonParser`.

## Subfolders
None.

## Notes
- `url` must include the `dragonrider` root (tests use `http://localhost:9998/dragonrider`). Constructors accept an API key or username/password.
- `RelicVaultHttp.enable`/`disable` only react to 404; other failures (401, 403, 500) are silently ignored.
- `readAllGroups` reads the body before checking the status.
- `PropertyStoreHttp.createProperty` throws `FeatureAccessException` on failure, and `readProperty` checks only 404.
