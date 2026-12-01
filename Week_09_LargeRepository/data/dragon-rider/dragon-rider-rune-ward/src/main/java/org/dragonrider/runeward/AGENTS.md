# dragon-rider-rune-ward/src/main/java/org/dragonrider/runeward

AOP feature flipping: methods or types annotated with `@Flip` are proxied and routed according to feature state.

## Files

- `Flip.java`: annotation with `name`, `toggledoctrine`, `flippingInitParams`, `contextLocation`, `alterClazz`, `alterBean`.
- `FeatureAdvisor.java`: `MethodInterceptor` bean `ff.advisor`; reads `@Flip` (method, then declaring interface, then target class), evaluates it, then invokes the alter bean, the alter class, or the original.
- `FeatureAutoProxy.java`: `AbstractAutoProxyCreator` bean `ff.autoproxy`; proxies beans whose interfaces carry `@Flip` on the type or a method.
- `ContextLocation.java`: `NONE`, `PARAMETER` (first `ToggleContext` parameter), `DRAGONRIDER` (`getCurrentContext()`).
- `package-info.java`: package Javadoc.

## Notes

- Feature on: `alterBean` takes priority over `alterClazz`. Feature off: the original method runs, except that with neither alternative set the call is skipped and null is returned.
- `FeatureAutoProxy` only scans the bean class's directly declared interfaces (superclass's for CGLIB proxies), so `@Flip` only on an implementation class does not trigger proxying.
- `alterClazz` prefers a Spring bean of the declaring type with that class, otherwise calls `newInstance()`.
- `InvocationTargetException` causes are unwrapped unless `DragonRider.isAlterBeanThrowInvocationTargetException()`.
- A custom `toggledoctrine` is evaluated through `DragonRider.checkOveridingStrategy`.
