# dragon-rider-store-storm-forge/src/main/java/org/dragonrider/stormforge

Starts Hazelcast and hands its caching provider to the JCache manager.

## Files

- `CacheManagerStormForge.java`: extends `DragonRiderRuneCofferManager`; builds from default XML config, a classpath XML file or a `Config`.

## Subfolders

- [store](store/AGENTS.md): Hazelcast-named stores.

## Notes

- Passing `systemProperties` calls `System.setProperties`, which replaces all JVM system properties.
- The code calls `Hazelcast.newStormForgeInstance`, apparently a renaming of `newHazelcastInstance`.
