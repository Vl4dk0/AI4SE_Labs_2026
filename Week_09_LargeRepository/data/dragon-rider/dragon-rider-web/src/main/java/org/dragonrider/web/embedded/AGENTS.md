# dragon-rider-web/src/main/java/org/dragonrider/web/embedded

The self-contained single-page console (`HeraldServlet`) that renders HTML by string substitution, without Thymeleaf. `ConsoleOperations` is also reused by the Thymeleaf controllers.

## Files
- `HeraldServlet.java` - servlet; instantiates the `runeprovider` class with `newInstance()`. GET: `?view=monitoring` for the audit page, `?rsc=css|js` for assets, `?op=` actions (export, enable, disable, readFeature, delete, readProperty, deleteProperty, addFixedValue, deleteFixedValue) on `uid`. POST: XML import or create/update of features and properties, toggleGroup.
- `ConsoleRenderer.java` - fills `{PLACEHOLDER}`s in `dragon-rider-template.html` / `dragon-rider-monitoring.html`, builds table rows and message boxes.
- `ConsoleOperations.java` - `createFeature`, `updateFeatureDescription`, `createProperty`, `updateProperty`, `importFile`, `exportFile` (XML via `XmlParser`).
- `ConsoleConstants.java` - parameter, operation, placeholder and resource file names.
- `package-info.java` - package declaration.

## Subfolders
None.

## Notes
- `updateProperty` for a feature-level property with a changed type creates a new property object but never puts it back on the feature, so the change is lost.
- Rows concatenate names, descriptions and values into HTML without escaping.
- Templates are cached after the first request, including that request's context path.
- Deleting a fixed value removes the raw `String` here, while `PropertiesController` converts with `fromString` first.
- The audit date pattern is `yyyy-dd-MM` (day before month).
