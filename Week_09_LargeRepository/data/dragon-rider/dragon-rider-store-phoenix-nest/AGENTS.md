# dragon-rider-store-phoenix-nest

**Backing technology: Redis** (Jedis client, `redis.clients.jedis`). Provides feature, property and event stores plus a distributed cache manager.

## Files

- `pom.xml`: Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `jedis`; `redis-maven-plugin` starts Redis around integration tests, failsafe runs them.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Implements `RelicVault`, `PropertyStore`, event repository and `DRAGONRIDERCacheManager`.
- All test classes are `@Ignore`d.
