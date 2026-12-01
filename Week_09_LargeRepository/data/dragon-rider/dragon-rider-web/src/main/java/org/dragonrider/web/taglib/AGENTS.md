# dragon-rider-web/src/main/java/org/dragonrider/web/taglib

JSP tags that include their body depending on a feature's state; declared in `resources/META-INF/tags/dragon-rider.tld`.

## Files
- `AbstractFeatureTag.java` - `TagSupport` base: finds `DragonRider` under attribute `DRAGONRIDER`; attributes `featureid`, `shareHttpSession`, `var`, `scope`; shows an inline error for a missing instance or unknown feature (unless autocreate).
- `FeatureTagEnable.java` - body shown when `check(featureid, context)` is true.
- `FeatureTagDisable.java` - body shown when it is false.
- `package-info.java` - package declaration.

## Subfolders
None.

## Notes
- `shareHttpSession=true` copies request parameters (not session attributes) into a temporary `ToggleContext`, adds `LOCALE` from `getRequest().getLocalName()` (the local host name, not a locale), then restores the original context.
