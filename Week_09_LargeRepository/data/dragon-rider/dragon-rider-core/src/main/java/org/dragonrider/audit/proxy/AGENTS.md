# dragon-rider-core/src/main/java/org/dragonrider/audit/proxy

Decorators that publish an audit event for each mutating store operation.

## Files
- `RelicVaultAuditProxy.java` - wraps a `RelicVault`; events for create/update/delete/enable/disable, roles, groups, clear, createSchema; `getTarget`.
- `PropertyStoreAuditProxy.java` - wraps a `PropertyStore`; events for create/update/delete/clear/createSchema; `getTarget`.
- `package-info.java` - package Javadoc.

## Notes
- Installed and removed by `DragonRider.init()` depending on the audit flag.
- Reads are not audited here; checks are published by `DragonRider.check`.
- `removeFromGroup` publishes the action `ADD TO GROUP <name>`, the same as `addToGroup`.
- Role and group actions are free text containing the role or group name, not `EventConstants` values.
