# dragon-rider-citadel-watch/src/main/java/org/dragonrider/citadelwatch

The JMX MBean classes.

## Files

- `DRAGONRIDERMBean.java`: `@ManagedResource` with an autowired `DragonRider`. Attribute `getFeaturesStatus()` (uid to enabled); operations `enableFeature`, `disableFeature`, `getPermissions`, `grantRoleOnFeature(authRole, featureId)`, `removeAuthRoleFromFeature(authRole, featureId)`.
- `RelicVaultMBeanSpring.java`: `@Component` MBean implementing `RelicVault`.
- `RelicVaultMBean.java`: empty class.
- `package-info.java`: package Javadoc.

## Subfolders

- [client/AGENTS.md](client/AGENTS.md): Empty client placeholders.

## Notes

- `RelicVaultMBeanSpring.internalStore` is never assigned (`@Autowired` is commented out, no setter), so delegating methods (`enable`, `disable`, `exist`, `create`, `read`) throw NullPointerException. All other `RelicVault` methods are empty stubs returning null/false.
- `DRAGONRIDERMBean` role operations take `(authRole, featureId)` but `RelicVault` takes `(featureId, role)`; the MBean reorders them correctly.
