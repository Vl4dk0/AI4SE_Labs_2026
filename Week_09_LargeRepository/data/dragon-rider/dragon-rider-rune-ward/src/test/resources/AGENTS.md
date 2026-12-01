# dragon-rider-rune-ward/src/test/resources

XML configuration for the module tests.

## Files

- `applicationContext-dragon-rider-rune-ward-test.xml`: component scan plus autocreating `DragonRider`.
- `applicationContext-no-annotation.xml`: beans, `ff.advisor` and `ff.autoproxy` declared by hand.
- `applicationContext-dragon-rider-placeholder.xml`: namespace tags and placeholders on `SampleBean`.
- `springctx-dragonridertags-1.xml`, `-2.xml`, `-3.xml` (`springctx-dragonridertags-2.xml`, `springctx-dragonridertags-3.xml`): `fileName`, bare tag, and `authManager` variants.
- `dragon-rider-test.xml`: feature `AwesomeFeature` and typed properties.

## Notes

- XML class and package names use `org.dragon-rider...`/`rune-ward`, unlike the Java packages, and tests load resource names spelled without hyphens (for example `applicationContext-dragonrider-runeward-test.xml`).
