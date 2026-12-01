# dragon-rider-store-council-seal

**Backing technology: HashiCorp Consul key/value store** (`com.orbitz.consul:consul-client` 0.14.0). Stores DragonRider features and properties as JSON strings in Consul.

## Files

- `pom.xml`: Depends on `dragon-rider-core`, `dragon-rider-utils-json`, `consul-client`, Jackson; `embedded-consul` for tests.

## Subfolders

- [src](src/AGENTS.md): Main and test sources.

## Notes

- Provides `RelicVault` and `PropertyStore` implementations through the core `KeyValue*` base classes; there is no event repository here.
- Group, role and enable/disable operations and `updateProperty` are not overridden in this module; they come from core superclasses.
