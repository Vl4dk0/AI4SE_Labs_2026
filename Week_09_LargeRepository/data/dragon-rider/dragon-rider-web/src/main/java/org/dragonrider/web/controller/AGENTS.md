# dragon-rider-web/src/main/java/org/dragonrider/web/controller

Controllers of the Thymeleaf console. Page controllers fill a Thymeleaf `WebContext` and render the view named by `successView`.

## Files
- `AbstractController.java` - template method `get`/`post`: language (`lang` parameter, session, cookie `dragonrider_console_language`), `uptime`, `version`, user info; exceptions become `msgType`/`msgInfo`. Also `parseQuery` (`sd`/`ed`, `yyyyMMdd-HHmmss`) and `buildQuery` (`slotfrom`/`slotto`).
- `AdminConsoleController.java` - interface (`process`, `getTemplateFile`) with no implementers.
- `HomeController.java` - `home`; POST handles XML import (multipart field `flipFile`), `op=createSchema`, `op=clearCache`.
- `FeaturesController.java` - `features`; GET `op` = enable, disable, addPermission, deletePermission, clearPermissions, deleteProperty; POST `op` = update, create, delete, renameFeature, copyFeature, toggleGroup (with `ope`).
- `PropertiesController.java` - `properties`; POST createProperty, updateProperty, deleteProperty, renameProperty, copyProperty; GET addFixedValue, deleteFixedValue (property name in `uid`).
- `SettingsController.java` - `settings`; GET `op=toggleAudit`.
- `AuditController.java` - `audit` trail from the `EventRepository` for a time window.
- `FeatureUsageController.java` - `featureUsage` page; sets the time window, charts are fetched by AJAX.
- `TimeSeriesController.java` - `timeSeries` page, same pattern.
- `InfosController.java` - `infos` (about) page.
- `NotFoundController.java` - `404` page.
- `OperationsController.java` - GET-only JSON/file endpoints under `api/`.
- `StaticResourceController.java` - serves `static/{css,js,font,img}/...` from the classpath with in-memory caching.

## Subfolders
None.

## Notes
- `api/` routes: `export` (XML download), `features[/{uid}]`, `properties[/{name}]`, `featureUsage/{pieHitRatio|barHitRatio|pieUserRatio|pieHostRatio|pieSourceRatio}`, `timeSeries`, `audit/{uuid}?key={timestamp}`. `post` is empty. Bare `api` has no `pathParts[2]` and would throw.
- Several state changes happen on GET. The permission check in `AbstractController.get` is commented out, so no role is enforced here.
- Form creation of features/properties and XML import/export are delegated to `embedded/ConsoleOperations`.
- `updateFeature` builds a new `Feature`, so an empty description or group field clears the old value; permissions and custom properties are kept.
- The shared `SimpleDateFormat` statics are not thread-safe; `AuditController` logs under `FeaturesController`'s logger.
- A missing static resource returns a text message without setting status 404.
