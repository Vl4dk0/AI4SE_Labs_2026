# dragon-rider-web/src/main/java/org/dragonrider/web

Root package `org.dragonrider.web`: the servlet entry points of the Thymeleaf console. The embedded console's servlet is in `embedded/`.

## Files
- `DragonRiderServlet.java` - base `HttpServlet`; `init` obtains the `DragonRider` through the static `getInstance()` of the `runeprovider` class, reads optional `customCSS`, sets up Thymeleaf (`views/view-{name}.html`, `thymeleaf.CustomMessageResolver`) and registers controllers in `mapOfControllers` keyed by view name.
- `DragonRiderDispatcherServlet.java` - subclass with `doGet`/`doPost`; routes on the first path segment.
- `package-info.java` - package declaration.

## Subfolders
- [bean/AGENTS.md](bean/AGENTS.md) - view model and constants.
- [console/AGENTS.md](console/AGENTS.md) - unused message resolver and image helper.
- [controller/AGENTS.md](controller/AGENTS.md) - page, JSON and static-resource controllers.
- [embedded/AGENTS.md](embedded/AGENTS.md) - `HeraldServlet` console and shared form operations.
- [taglib/AGENTS.md](taglib/AGENTS.md) - JSP `enable`/`disable` tags.
- [thymeleaf/AGENTS.md](thymeleaf/AGENTS.md) - message resolver and feature attribute processors.
- [utils/AGENTS.md](utils/AGENTS.md) - file and request helpers.

## Notes
- Routes (relative to the servlet mapping): `home` (default), `features`, `properties`, `infos`, `settings`, `audit`, `featureUsage`, `timeSeries`, `404`, plus `static/...` and `api/...`.
- Adding a page: subclass `AbstractController`, register it with `addController` in `DragonRiderServlet.init`, add `views/view-<name>.html`.
- An unknown path in `doGet`/`doPost` only reassigns `targetView` to `404` and renders nothing (empty response).
- `init` does not call `super.init(servletConfig)`, unlike `HeraldServlet`.
- Errors while loading the provider concatenate the still-null `runeprovider` field into the message instead of the class name.
