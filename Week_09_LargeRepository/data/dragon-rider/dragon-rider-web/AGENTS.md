# dragon-rider-web

Java 8 jar with the servlet-based web consoles and JSP feature tags on top of `dragon-rider-core`. It has two independent consoles: the Thymeleaf console (`DragonRiderDispatcherServlet`) and the older single-page embedded console (`HeraldServlet`).

## Files
- `pom.xml` - depends on `dragon-rider-core`, Thymeleaf 3.0.11, commons-fileupload/io, JSTL; servlet and JSP APIs are `provided`.

## Subfolders
- [src/AGENTS.md](src/AGENTS.md) - main code, resources and tests.

## Notes
- Both servlets need the init parameter `runeprovider` (a `RuneProvider` class name) and publish the `DragonRider` instance as servlet-context attribute `DRAGONRIDER`, which the JSP tags read.
- The REST API is not here; see `dragon-rider-webapi` and `dragon-rider-webapi-gryphon-codex`. The console's own `/api/...` JSON endpoints are separate (`OperationsController`).
