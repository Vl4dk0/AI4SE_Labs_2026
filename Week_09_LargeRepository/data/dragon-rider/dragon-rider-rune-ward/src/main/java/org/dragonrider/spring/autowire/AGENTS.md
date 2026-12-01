# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/autowire

Injects feature and property values into annotated fields of Spring beans.

## Files

- `AutowiredDRAGONRIDERBeanPostProcessor.java`: `BeanPostProcessor` bean `dragonrider.autowiringpostprocessor`; scans fields including superclasses.
- `DRAGONRIDERFeature.java`: annotation (`value`, `required` default true); field may be `Feature`, `Boolean` or `boolean`.
- `DRAGONRIDERProperty.java`: annotation (`value`, `required`); field may be a `Property` type or its value type, including primitives.
- `package-info.java`: package Javadoc.

## Notes

- Values are injected once at bean initialization; later store changes are not reflected in plain values.
- Only fields are processed, although the annotations also allow methods and parameters.
