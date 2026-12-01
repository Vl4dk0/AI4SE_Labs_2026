# dragon-rider-strategy-oracle-brew/src/main/java/org/dragonrider/oraclebrew

The strategy, the singleton holding the Drools session, and the fact passed to rules.

## Files

- `DragonRiderOracleBrewToggleDoctrine.java`: extends `RevolvingDoctrine`; configured with init param `basename` (kmodule session) or `ruleFiles` (comma-separated DRL classpath resources).
- `DragonRiderOracleBrewService.java`: singleton; `initFromBaseName`, `initFromRulesFiles`, `evaluate(request)` (sets global `store`, inserts, fires rules, deletes).
- `DragonRiderOracleBrewRequest.java`: fact with `featureName`, `relicvault`, `executionContext`, `toggled`, `evaluated`.
- `package-info.java`: package Javadoc.

## Notes

- Rules must set `toggled`; it defaults to false.
- The session is initialized once per JVM; later strategies with other `basename`/`ruleFiles` silently reuse the first.
- `evaluate` is not synchronized although the `KieSession` and its global are shared.
- Likely bug: `getInitParams()` always puts both keys, and `init` tests `containsKey("basename")` first, so params round-tripped from a `ruleFiles` strategy would call `initFromBaseName(null)`.
- `loadResourceAsString` uses the system class loader and does not check for a missing resource.
