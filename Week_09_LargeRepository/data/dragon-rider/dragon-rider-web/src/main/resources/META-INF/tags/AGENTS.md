# dragon-rider-web/src/main/resources/META-INF/tags

JSP tag library descriptor.

## Files
- `dragon-rider.tld` - URI `http://www.dragon-rider.org/taglibs/dragon-rider`; tags `enable` and `disable` with attributes `featureid` (required), `shareHttpSession`, `var`, `scope`.

## Subfolders
None.

## Notes
- `tag-class` values are `org.dragon-rider.web.taglib.*`, but the classes are in `org.dragonrider.web.taglib`, so a JSP container cannot load them.
