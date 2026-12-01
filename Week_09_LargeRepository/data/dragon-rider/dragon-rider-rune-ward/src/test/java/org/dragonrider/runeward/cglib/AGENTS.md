# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/cglib

Runs the flipping tests with an extra AspectJ CGLIB proxy.

## Files

- `FeatureAdvisorCGLIBTest.java`: profile `cglib`; also covers whole-type flipping.
- `AspectConfiguration.java`: `@EnableAspectJAutoProxy(proxyTargetClass = true)` for that profile.
- `Aspect.java`: pass-through around advice on `org.dragonrider..*`.
