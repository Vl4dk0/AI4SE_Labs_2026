# dragon-rider-rune-ward/src/test/java/org/dragonrider/placeholder

Tests of XML placeholders and annotation injection.

## Files

- `PlaceHolderTest.java`: checks placeholder values on `SampleBean` and `@DRAGONRIDERFeature`/`@DRAGONRIDERProperty` fields.
- `SampleBean.java`: bean with `int p`, `boolean f`.
- `PropertyExotic.java`: custom `Property<String>` whose `fromString` upper-cases.
