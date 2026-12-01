# dragon-rider-web/src/main/java/org/dragonrider/web/console

Helpers that nothing else in the repository references.

## Files
- `CustomMessageResolver.java` - Thymeleaf `IMessageResolver` over `dragon-rider-messages*.properties`, loading without an explicit UTF-8 reader.
- `ImageProvider.java` - singleton that loads `static/img/<name>.<type>`, resizes to 130x180 and caches Base64.

## Subfolders
None.

## Notes
- The resolver actually used is `../thymeleaf/CustomMessageResolver` (imported by `DragonRiderServlet`).
- `ImageProvider.addImageToContext` always sets the variable `flagFrance`, whatever the image name.
