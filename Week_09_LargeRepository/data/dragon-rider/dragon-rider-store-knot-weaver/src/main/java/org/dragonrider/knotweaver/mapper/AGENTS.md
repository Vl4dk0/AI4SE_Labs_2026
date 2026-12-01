# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver/mapper

Converts Neo4j `Node`s into domain objects.

## Files

- `KnotWeaverMapper.java`: Static `fromNode2Feature`, `fromNode2FlippingStrategy`, `fromNode2Property`.
- `package-info.java`: Package declaration.

## Notes

- Strategy init params are `key=value` strings split on `=`; a value containing `=` is truncated.
