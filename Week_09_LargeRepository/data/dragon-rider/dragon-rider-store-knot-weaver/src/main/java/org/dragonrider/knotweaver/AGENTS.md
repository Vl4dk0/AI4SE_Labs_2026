# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver

The graph model: node labels, relationship types and Cypher queries.

## Files

- `DragonRiderKnotWeaverConstants.java`: Node attribute names and parameterized `QUERY_CYPHER_*` strings.
- `DragonRiderKnotWeaverLabels.java`: Labels `DRAGONRIDER_FEATURE`, `_FEATURE_GROUP`, `_PROPERTY`, `_FEATURE_PROPERTY`, `_FLIPPING_STRATEGY`.
- `DragonRiderKnotWeaverRelationShips.java`: `STRATEGY_OF`, `MEMBER_OF`, `PROPERTY_OF`.
- `package-info.java`: Package declaration.

## Subfolders

- [mapper](mapper/AGENTS.md): Node to domain object mapping.
- [store](store/AGENTS.md): Neo4j stores.

## Notes

- Direction: strategy `-[STRATEGY_OF]->` feature, feature property `-[PROPERTY_OF]->` feature, feature `-[MEMBER_OF]->` group.
- Global properties (`DRAGONRIDER_PROPERTY`) and per-feature ones (`DRAGONRIDER_FEATURE_PROPERTY`) use different labels.
- Queries use the `{param}` placeholder syntax.
