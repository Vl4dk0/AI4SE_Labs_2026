# dragon-rider-core/src/test/java/org/dragonrider/test

Test suite: facade tests, shared test support, and per-package subfolders.

## Files
- `AbstractDragonRiderTest.java` - base class with mock `AuthorizationsManager`/`ToggleDoctrine`; subclasses implement `initDragonRider`.
- `AssertDragonRider.java` - fluent assertions on a `DragonRider`.
- `TestConstantsDragonRider.java` - feature, group and role ids of the standard data set.
- `DefinedPermissionSecurityManager.java` - fixed-permission `AuthorizationsManager`.
- `DragonRiderTest.java` - facade behaviour.
- `DragonRiderInitializationTest.java` - constructors.
- `DragonRider_autocreate_multithreaded_Test.java` - concurrent autocreate, with a delaying vault.
- `FeatureTest.java` - `Feature` constructors, copy, properties, `toString`.

## Subfolders
- [`audit/AGENTS.md`](audit/AGENTS.md) - events, publisher, repositories, proxies.
- [`cache/AGENTS.md`](cache/AGENTS.md) - cache proxy and polling.
- [`parser/AGENTS.md`](parser/AGENTS.md) - XML parsing.
- [`property/AGENTS.md`](property/AGENTS.md) - properties and property stores.
- [`security/AGENTS.md`](security/AGENTS.md) - permission checks.
- [`store/AGENTS.md`](store/AGENTS.md) - feature stores.
- [`strategy/AGENTS.md`](strategy/AGENTS.md) - toggle strategies.
- [`utils/AGENTS.md`](utils/AGENTS.md) - utilities and JDBC test helpers.
- [`web/AGENTS.md`](web/AGENTS.md) - `ApiConfig`.
