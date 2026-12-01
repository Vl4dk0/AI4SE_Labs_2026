# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/placeholder

Replaces `@dragonriderProperty{name}` and `@dragonriderFeature{name}` in Spring bean definitions.

## Files

- `DragonRiderPropertiesPlaceHolderConfigurer.java`: `BeanFactoryPostProcessor` that visits every other bean definition.
- `PropertiesPlaceHolderBeanDefinitionVisitor.java`: `parseStringValue` resolves properties (recursively, with cycle detection) and feature enabled flags; snapshots both maps at construction.
- `package-info.java`: package Javadoc.

## Notes

- Bug: the feature branch calls `builder.replace(startIndex, endIndex + PLACEHOLDER_FEATURE_PREFIX.length(), ...)` instead of using the suffix length, removing text after the placeholder.
- Bug: the feature search starts from an index in the original `strVal`, not the already substituted buffer.
