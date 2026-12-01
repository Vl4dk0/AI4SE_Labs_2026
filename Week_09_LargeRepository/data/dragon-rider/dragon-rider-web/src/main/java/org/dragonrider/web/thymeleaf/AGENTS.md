# dragon-rider-web/src/main/java/org/dragonrider/web/thymeleaf

Thymeleaf extensions: the console's message resolver and unfinished `enable`/`disable` attribute processors.

## Files
- `CustomMessageResolver.java` - UTF-8 resolver for `dragon-rider-messages[_<language>].properties`; the one registered by `DragonRiderServlet`.
- `DRAGONRIDERDialect.java` - empty `AbstractDialect` subclass.
- `DragonRiderEnableAttrProcessor.java` - conditional-visibility processor using `check(feature)`.
- `DragonRiderDisableAttrProcessor.java` - the negation.

## Subfolders
None.

## Notes
- The processors are never registered (constructors are `protected`, the dialect provides none) and each evaluation uses `new DragonRider()`, not the application's instance.
- Locale files are chosen by language only (`pt` for a pt_BR locale, so `_pt_BR` is not matched). A key missing from an existing locale file does not fall back to the default file; it renders a red "not found".
