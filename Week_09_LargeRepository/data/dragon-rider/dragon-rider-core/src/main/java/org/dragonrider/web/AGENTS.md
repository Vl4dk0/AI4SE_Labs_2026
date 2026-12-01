# dragon-rider-core/src/main/java/org/dragonrider/web

Configuration beans and constants shared with the web modules (no servlet code here).

## Files
- `ApiConfig.java` - REST API settings: authentication/authorization flags, users, API keys, permissions, host, port, context; implements `RuneProvider`.
- `ApiConfigBuilder.java` - fluent builder for `ApiConfig`.
- `DragonRiderWebConstants.java` - operation, resource, parameter, role (`READ`, `WRITE`) and header names.
- `RuneProvider.java` - `getDragonRider()`.
- `package-info.java` - package Javadoc.

## Notes
- Users and keys are held in memory as given (no hashing).
- `createApiKey` and `createUser` share one `permissions` map keyed by key or user name.
