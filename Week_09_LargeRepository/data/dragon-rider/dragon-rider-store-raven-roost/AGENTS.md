# dragon-rider-store-raven-roost

**Backing technology: Ehcache 2.x** (`net.sf.ehcache:ehcache` 2.10.6, `net.sf.ravenroost` imports), with Terracotta toolkit jars in test scope for clustering. Provides stores and a cache provider.

## Files

- `pom.xml`: Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `ehcache`; sets `tc.config` before integration tests; the Terracotta server plugin is commented out.
- `.gitignore`: Ignores `/target`.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Implements `RelicVault`, `PropertyStore` and `DRAGONRIDERCacheManager`; the event repository is a stub.
