# dragon-rider-store-knot-weaver

**Backing technology: Neo4j** (`org.neo4j:neo4j`, embedded `GraphDatabaseService`, Cypher). Stores features, groups, strategies and properties as graph nodes.

## Files

- `pom.xml`: Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `neo4j` (plus Neo4j test jars); configures the failsafe plugin.
- `README.md`: Catalogue of the Cypher queries and a sample graph creation script.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Implements `RelicVault` and `PropertyStore` abstractions; no event repository.
