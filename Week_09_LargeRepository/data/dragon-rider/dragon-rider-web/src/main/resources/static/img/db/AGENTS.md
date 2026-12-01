# dragon-rider-web/src/main/resources/static/img/db

Backend logos shown on the home and about pages.

## Files
- `db-*.png` - one logo each for: council-seal, dragon-hoard, ember-forge, ember-ledger, eureka, goblin-vault, guild-charter, inmemory, jdbc, jhipster, knot-weaver, maria, mongo, oracle, phoenix-nest, phoenix-vault, postgres, raven-roost, sorceress-chronicle, sqlserver, storm-forge, terracotta, titan-hold-griffin-seal, titan-vault, willow-ledger, wyvern-spring.

## Subfolders
None.

## Notes
- `view-home.html` loads `db-<name>.png` with the name from `HomeBean`, a lowercased class-name suffix without hyphens (e.g. `emberforge`), so hyphenated files such as `db-ember-forge.png` are not matched.
