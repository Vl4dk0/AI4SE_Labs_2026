# dragon-rider (repository root)

Multi-module Maven project (`org.dragon-rider:dragon-rider-parent`, 1.8.3, Java 8) for feature toggles ("feature flipping") and typed runtime properties. The facade is `org.dragonrider.DragonRider` in `dragon-rider-core`.

## How to navigate
Every folder has an `AGENTS.md`. Start with the module below, then follow its `Subfolders` links.

## Files
- `pom.xml`: parent POM with module list, dependency versions, plugins and profiles.
- `.java-version`: Java version `1.8.0.162`.

## Subfolders

### Core and shared
- [dragon-rider-core](dragon-rider-core/AGENTS.md): facade, store contracts, in-memory and JDBC stores, proxies, strategies, XML configuration.
- [dragon-rider-test](dragon-rider-test/AGENTS.md): shared contract tests that other modules extend.
- [dragon-rider-utils-json](dragon-rider-utils-json/AGENTS.md): JSON parsing and mapping of features, properties, events.

### Integrations
- [dragon-rider-rune-ward](dragon-rider-rune-ward/AGENTS.md): Spring (`@Flip` AOP, injection, XML namespace, placeholders).
- [dragon-rider-security-spring](dragon-rider-security-spring/AGENTS.md): Spring Security authorization manager.
- [dragon-rider-strategy-oracle-brew](dragon-rider-strategy-oracle-brew/AGENTS.md): Drools rule-based toggle strategy.
- [dragon-rider-citadel-watch](dragon-rider-citadel-watch/AGENTS.md): JMX management.
- [dragon-rider-herald-hall](dragon-rider-herald-hall/AGENTS.md): interactive command-line console.

### Web
- [dragon-rider-web](dragon-rider-web/AGENTS.md): servlet web consoles and JSP tags.
- [dragon-rider-webapi](dragon-rider-webapi/AGENTS.md): container-neutral JAX-RS REST resources.
- [dragon-rider-webapi-gryphon-codex](dragon-rider-webapi-gryphon-codex/AGENTS.md): Jersey 2 packaging, security, Swagger, HTTP client stores.

### Stores
Module names do not name the technology; use this table.

| Module | Backing technology |
|---|---|
| [council-seal](dragon-rider-store-council-seal/AGENTS.md) | Consul KV |
| [dragon-hoard](dragon-rider-store-dragon-hoard/AGENTS.md) | CouchDB |
| [ember-forge](dragon-rider-store-ember-forge/AGENTS.md) | Apache Ignite (JCache) |
| [ember-ledger](dragon-rider-store-ember-ledger/AGENTS.md) | Netflix Archaius |
| [goblin-vault](dragon-rider-store-goblin-vault/AGENTS.md) | HBase |
| [guild-charter](dragon-rider-store-guild-charter/AGENTS.md) | Apache Commons Configuration |
| [knot-weaver](dragon-rider-store-knot-weaver/AGENTS.md) | Neo4j |
| [phoenix-nest](dragon-rider-store-phoenix-nest/AGENTS.md) | Redis |
| [raven-roost](dragon-rider-store-raven-roost/AGENTS.md) | Ehcache 2.x |
| [rune-coffer](dragon-rider-store-rune-coffer/AGENTS.md) | JCache (JSR-107) |
| [shaman-scroll-v3](dragon-rider-store-shaman-scroll-v3/AGENTS.md) | MongoDB |
| [sorceress-chronicle](dragon-rider-store-sorceress-chronicle/AGENTS.md) | Cassandra |
| [spring-sky-charter](dragon-rider-store-spring-sky-charter/AGENTS.md) | Spring Cloud Config (not in the root `<modules>`) |
| [storm-forge](dragon-rider-store-storm-forge/AGENTS.md) | Hazelcast (JCache) |
| [titan-hold-griffin-seal](dragon-rider-store-titan-hold-griffin-seal/AGENTS.md) | AWS SSM Parameter Store |
| [titan-hold-phoenix-vault](dragon-rider-store-titan-hold-phoenix-vault/AGENTS.md) | AWS DynamoDB |
| [titan-vault](dragon-rider-store-titan-vault/AGENTS.md) | Couchbase |
| [willow-ledger](dragon-rider-store-willow-ledger/AGENTS.md) | JDBC (Spring `JdbcTemplate`) |
| [wyvern-spring](dragon-rider-store-wyvern-spring/AGENTS.md) | Elasticsearch |

### Build resources
- [src](src/AGENTS.md): license files for the Maven license plugin.

## Notes
- Names are inconsistent: Java packages use `org.dragonrider`, while many XML, resource and config references use `dragon-rider` (for example `org.dragon-rider...` class names, which are not valid Java packages). Check the exact spelling on both sides when something fails to load.
- Surefire: the `unit-test` execution excludes `**/*IT.java`; the `integration-test` execution runs them unless `skipITs` is set.
- The build rewrites license headers in `src/main/java` and `src/test` during `process-sources`.
- These docs were written from reading the code; nothing was built or run.
