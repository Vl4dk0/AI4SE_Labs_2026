# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/store

The reverse direction and a config-server hook.

## Files

- `DragonRiderPropertyStoreSpringConfig.java`: extends `AbstractPropertyStore` over a `PropertySource<Property<?>>`; `createProperty`, `deleteProperty`, `clear` throw `UnsupportedOperationException`.
- `DragonRiderEnvironmentRepository.java`: implements `EnvironmentRepository`; `findOne` returns `null` (stub).

## Notes

- `listPropertyNames` tests `propertySource.getClass().isAssignableFrom(EnumerablePropertySource.class)`, which is reversed: concrete enumerable sources yield an empty set, so `readAllProperties` is empty too.
- `readProperty` does not throw `PropertyNotFoundException`.
