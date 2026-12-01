# dragon-rider-core/src/main/java/org/dragonrider/core

Core domain model and SPI of feature toggling.

## Files
- `Feature.java` - uid, enable, description, group, permissions, `ToggleDoctrine`, custom properties; copy constructor; `toJson`.
- `RelicVault.java` - feature store interface: CRUD, enable/disable, roles, groups, `importFeatures`, `createSchema`.
- `ToggleDoctrine.java` - strategy interface: `init(featureName, params)`, `getInitParams`, `evaluate(featureName, store, context)`.
- `ToggleContext.java` - key/value parameters passed to strategies, with typed getters and putters.
- `package-info.java` - package Javadoc.

## Notes
- Custom strategies need a public no-argument constructor (see `MappingUtil.instanceToggleDoctrine`); their state must round-trip through the string map of `getInitParams`. Base class: `strategy/RevolvingDoctrine`.
- `Feature.fromJson` is a stub that returns `null`.
