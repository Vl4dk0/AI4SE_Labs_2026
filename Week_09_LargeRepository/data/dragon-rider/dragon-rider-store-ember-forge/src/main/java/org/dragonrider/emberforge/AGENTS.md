# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge

Entry point that adapts an Ignite instance to the DragonRider JSR107 cache manager.

## Files

- `DragonRiderCacheManagerEmberForge.java`: `extends DragonRiderRuneCofferManager`; constructors take nothing, an XML config file name, `EmberForgeConfiguration` or `EmberForge` (the first three call `Ignition.start`).

## Subfolders

- [runecoffer](runecoffer/AGENTS.md): JCache provider and manager over Ignite.
- [store](store/AGENTS.md): Ignite-backed stores.

## Notes

- `initCachingProvider` ignores its class name argument and calls `setCachingProvider`, which initializes the caches.
