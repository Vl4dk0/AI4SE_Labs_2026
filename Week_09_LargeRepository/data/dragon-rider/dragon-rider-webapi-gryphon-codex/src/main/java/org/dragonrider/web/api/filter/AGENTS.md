# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/filter

Request filtering and Jersey lifecycle logging.

## Files
- `ApiKeyValidatorFilter.java` - checks header `X-DRAGONRIDER-APIKEY` against a static map of `ApiKey`, with expiry (401).
- `ApiKey.java` - user id, key value, expiration date.
- `JerseyApplicationEventListener.java` - logs application events, creates request listeners.
- `JerseyRequestEventListener.java` - logs request events and exceptions.

## Subfolders
None.

## Notes
- The application does not register `ApiKeyValidatorFilter`; normal API-key login is done by `security/DragonRiderAuthenticationFilter`.
- The filter throws `NullPointerException` if no key map was set or a key has no expiration date.
