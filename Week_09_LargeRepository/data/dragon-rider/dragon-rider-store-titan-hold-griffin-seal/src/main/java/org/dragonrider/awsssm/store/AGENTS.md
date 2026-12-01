# dragon-rider-store-titan-hold-griffin-seal/src/main/java/org/dragonrider/awsssm/store

The single implementation class.

## Files

- `PropertyStoreTitanHoldGRIFFINSEAL.java`: extends `AbstractPropertyStore` over `AWSSimpleSystemsManagement`; also `loadFromXMLFile` / `loadFromXMLFileStream`.

## Notes

- Layout: one `String` parameter per property at `<path>/<name>`; the path must start with `/` and not end with `/`.
- Type and fixed values are not stored; reads return `EstateScroll`.
- `readAllProperties` calls `new EstateScroll(parameter.getValue())`, a name-only constructor: entries get the value as their name and no value.
- `getParametersByPath` is called once with no `NextToken` handling, so listing, reading all and `clear` see only the first page; `clear` also sends all names in one `deleteParameters` call.
