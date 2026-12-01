# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver/store

Store implementations running Cypher through `GraphDatabaseService`.

## Files

- `RelicVaultKnotWeaver.java`: `extends AbstractRelicVault`; `createSchema` adds uniqueness constraints on feature `uid` and group `name`.
- `PropertyStoreKnotWeaver.java`: `extends AbstractPropertyStore`; `createSchema` is an empty TODO.
- `package-info.java`: Package declaration.

## Notes

- Create/update Cypher is built by string concatenation of names, values, descriptions and roles: a quote breaks the query and allows Cypher injection.
- `addToGroup` also uses the group name as a Cypher identifier when creating the group, so names that are not valid identifiers fail.
- Most methods call `beginTx()` and `success()` but never close the transaction; only `RelicVaultKnotWeaver.createSchema` uses try-with-resources.
- `update` is split over several transactions, so it is not atomic.
