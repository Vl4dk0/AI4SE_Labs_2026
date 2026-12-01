# dragon-rider-core/src/main/java/org/dragonrider/property/store

Persistence of properties.

## Files
- `PropertyStore.java` - interface: exist, create, read (optionally with default), update, delete, readAll, names, clear, import, `createSchema`.
- `AbstractPropertyStore.java` - shared import (also from XML), update as delete plus create, `toJson`.
- `InMemoryPropertyStore.java` - `LinkedHashMap` store, optionally loaded from XML.
- `EstateLedger.java` - JDBC store on the properties table.
- `JdbcPropertyMapper.java` - `ResultSet` row to `Property` (fixed values are comma-separated); also used by `RelicLedger`.
- `package-info.java` - package Javadoc.

## Notes
- `EstateLedger.updateProperty(name, value)` checks only that the value parses, not that it is one of the fixed values.
- `EstateLedger.createSchema` ignores the query builder's schema when testing whether the table exists.
- The key/value variant is `store/kv/KeyValuePropertyStore`.
