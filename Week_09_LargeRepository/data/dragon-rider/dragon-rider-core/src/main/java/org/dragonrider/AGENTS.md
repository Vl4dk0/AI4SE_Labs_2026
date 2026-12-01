# dragon-rider-core/src/main/java/org/dragonrider

Root package `org.dragonrider`: the `DragonRider` facade and all core sub-packages.

## Files
- `DragonRider.java` - facade over a `RelicVault`, `PropertyStore`, `EventRepository`/`EventPublisher` and optional `AuthorizationsManager`: `check`, `checkOveridingStrategy`, feature/group/property CRUD, `autoCreate`, `audit`, `cache`, `createSchema`, `exportFeatures`, `parseXmlConfig`, `stop`.
- `package-info.java` - package Javadoc.

## Subfolders
- [`audit/AGENTS.md`](audit/AGENTS.md) - events, publishing, repositories, charts, audit proxies.
- [`cache/AGENTS.md`](cache/AGENTS.md) - cache proxy, in-memory cache, polling.
- [`conf/AGENTS.md`](conf/AGENTS.md) - XML configuration parsing and export.
- [`core/AGENTS.md`](core/AGENTS.md) - `Feature`, `RelicVault`, `ToggleDoctrine`, `ToggleContext`.
- [`exception/AGENTS.md`](exception/AGENTS.md) - runtime exceptions.
- [`mapper/AGENTS.md`](mapper/AGENTS.md) - bean/storage mapper interfaces.
- [`property/AGENTS.md`](property/AGENTS.md) - typed properties and property stores.
- [`security/AGENTS.md`](security/AGENTS.md) - authorization SPI.
- [`store/AGENTS.md`](store/AGENTS.md) - feature stores and SQL building.
- [`strategy/AGENTS.md`](strategy/AGENTS.md) - built-in toggle strategies.
- [`utils/AGENTS.md`](utils/AGENTS.md) - static helpers.
- [`web/AGENTS.md`](web/AGENTS.md) - configuration beans and constants for web modules.

## Notes
- Defaults are in-memory for features, properties and events. `new DragonRider(String)` loads features and properties from a classpath XML; `new DragonRider(InputStream)` loads features only.
- `check` order: feature `isEnable()`, then `isAllowed` (only if an `AuthorizationsManager` is set; a feature without permissions is allowed), then the feature's `ToggleDoctrine`; the result is audited when audit is on.
- `autoCreate` makes `getFeature`/`enable`/`disable` create a missing feature instead of throwing `FeatureNotFoundException` (`getFeature` creates it disabled).
- Audit proxies are applied lazily in `init()` (first call to a `get*` accessor). `setEnableAudit` resets `initialized`; `setRelicVault`/`setPropertiesStore` do not, so a store set after init is not wrapped.
- `cache(manager)` installs one `DragonRiderCacheProxy` as both feature and property store. `getConcreteRelicVault()`/`getConcretePropertyStore()` unwrap audit and cache proxies.
- The `ToggleContext` is held per thread (`getCurrentContext`, `removeCurrentContext`).
