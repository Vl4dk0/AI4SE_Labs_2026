# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources/domain

Jackson/Swagger-annotated beans exchanged by the REST API.

## Files
- `FeatureApiBean.java` - uid, enable, description, group, permissions, toggle doctrine, custom properties; built from `Feature`.
- `ToggleDoctrineApiBean.java` - strategy class name and init params.
- `PropertyApiBean.java` - name, type, value, fixed values; `asProperty()` converts back via `PropertyFactory`.
- `RelicVaultApiBean.java` - store class, feature and group names, counts, cache.
- `PropertyStoreApiBean.java` - store class, property names, cache.
- `CacheApiBean.java` - provider, cached store and names when the store is a `DragonRiderCacheProxy`.
- `DragonRiderStatusApiBean.java` - uptime, autocreate, version, store, event repository, authorizations.
- `AuthorizationsManagerApiBean.java` - manager class and all permissions.
- `EventRepositoryApiBean.java` - repository type, hit count, pie and bar chart for a window.
- `FeatureMonitoringApiBean.java` - per-feature name, hit count, charts.
- `PieChartApiBean.java`, `PieSectorApiBean.java` - pie chart.
- `BarChartApiBean.java` - bar chart.
- `BarSeriesApiBean.java`, `GroupApiBean.java` - bar series and group with full features; not referenced elsewhere.
- `GroupDescApiBean.java` - group name and feature uids (used by `/store/groups`).
- `package-info.java` - package declaration.

## Subfolders
None.
