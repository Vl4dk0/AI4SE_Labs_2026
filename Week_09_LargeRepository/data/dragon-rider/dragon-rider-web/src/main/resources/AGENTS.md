# dragon-rider-web/src/main/resources

Classpath resources: Thymeleaf views, embedded-console assets, i18n bundles and sample configuration.

## Files
- `dragon-rider-template.html` - embedded console main page (modals, `{...}` placeholders).
- `dragon-rider-monitoring.html` - embedded console audit page.
- `dragon-rider-embedded.js` - bundled jQuery 1.9.1 and other library code plus embedded-console functions.
- `dragon-rider-embedded.css` - Bootstrap 2.3.2 based stylesheet for the embedded console.
- `dragon-rider-messages.properties` - default UI texts.
- `dragon-rider-messages_{de,en,es,fr,ja,pt_BR}.properties` - translations.
- `dragon-rider.xml` - sample features and properties configuration.
- `jetty.xml` - Jetty `HttpConfiguration` snippet (ports).

## Subfolders
- [META-INF/tags/AGENTS.md](META-INF/tags/AGENTS.md) - JSP tag library descriptor.
- [static/AGENTS.md](static/AGENTS.md) - CSS, JS, fonts, images of the Thymeleaf console.
- [views/AGENTS.md](views/AGENTS.md) - Thymeleaf pages and fragments.

## Notes
- `dragon-rider-embedded.js` declares functions with hyphens in their names (e.g. `function dragon-rider_getPathFromUrl`), which is a JavaScript syntax error (confirmed with `node --check`).
- `de` and `fr` lack the audit, time series, monitoring, setting and clear-cache keys; `ja` lacks the clear-cache keys.
- `dragon-rider.xml` uses type names such as `org.dragon-rider.property.PropertyInt`, which are not valid Java package names (code is under `org.dragonrider`).
