# dragon-rider-core/src/main/java/org/dragonrider/property/multi

Abstract bases for multi-valued properties; concrete subclasses are not in this module's main code.

## Files
- `AbstractPropertyMultiValued.java` - `Property<C>` that is also a `Collection<T>`; parses a delimited string (default `,`).
- `AbstractPropertyList.java` - also implements `List<T>`; `fromString` returns an `ArrayList`.
- `AbstractPropertySet.java` - also implements `Set<T>`; `fromString` returns a `HashSet`.
- `AbstractPropertyMap.java` - `Property<M>` that is also a `Map<String,T>` (delegates the basic map operations).
- `package-info.java` - package Javadoc.

## Notes
- `fromString` splits into strings without converting to `T`; subclasses with non-string elements must override it.
- `add` returns `false` and does nothing while the value is `null`.
