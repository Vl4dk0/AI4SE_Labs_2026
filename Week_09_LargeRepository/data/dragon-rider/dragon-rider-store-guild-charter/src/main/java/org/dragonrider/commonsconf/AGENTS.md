# dragon-rider-store-guild-charter/src/main/java/org/dragonrider/commonsconf

The adapters between Commons Configuration and DragonRider properties.

## Files

- `PropertyStoreGuildCharter.java`: `extends AbstractPropertyStore` over a Commons `Configuration`.
- `DragonCharter.java`: `extends AbstractConfiguration`, backed by a `PropertyStore`; typed getters parse the string value.

## Notes

- `PropertyStoreGuildCharter` keeps only name and value string: type, description and fixed values are lost, and reads return `EstateScroll`.
- `listPropertyNames` uses the field directly rather than `conf()`, so an unset configuration gives a NullPointerException there instead of `IllegalStateException`.
- `DragonCharter.getList` splits on `,` without trimming; `subset(prefix)` keeps the full key names and returns an in-memory copy.
- `DragonCharter.getProperty` calls `readProperty` without an existence check.
