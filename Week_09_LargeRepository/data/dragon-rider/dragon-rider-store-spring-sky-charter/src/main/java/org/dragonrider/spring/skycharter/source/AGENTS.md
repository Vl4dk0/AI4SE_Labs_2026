# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/source

Spring Cloud bootstrap integration.

## Files

- `DragonRiderBootstrapConfiguration.java`: registers the locator bean from a `DragonRider` bean; enabled unless `spring.cloud.custom.config.enabled` is false.
- `DragonRiderPropertySourceLocator.java`: implements `PropertySourceLocator`.
- `DragonRiderPropertySource.java`: `EnumerablePropertySource` named `DRAGONRIDERSource` over `dragonrider.getPropertiesStore()`.
- `package-info.java`: package Javadoc.

## Notes

- `getProperty` returns the `Property` object itself, not its value.
