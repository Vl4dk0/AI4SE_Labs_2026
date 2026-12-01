# dragon-rider-web/src/main/java/org/dragonrider/web/bean

Value objects and constants used by the Thymeleaf console.

## Files
- `HomeBean.java` - home page model: version, uptime, feature/group/property counts, and lowercased short names of the feature store, property store, event repository, authorizations manager and cache provider (`disabled` when absent).
- `Interval.java` - start/end time pair.
- `WebConstants.java` - view names, request parameters (`op`, `uid`, `ope`, `lang`, `sd`, `ed`), operation names, graph names, servlet init params, attribute names, roles `DRAGONRIDER_CONSOLE_READ/WRITE/ADMIN`.

## Subfolders
None.

## Notes
- Short names are class names with `RelicVault`/`PropertyStore`/`EventRepository` removed and lowercased; the home view uses them to build image file names.
- `nbEvents` is never assigned.
- `TEMPLATE_FILE*` and `RESOURCE_*_FILE` here name `.dat` files; the embedded console uses the real names in `embedded/ConsoleConstants`.
