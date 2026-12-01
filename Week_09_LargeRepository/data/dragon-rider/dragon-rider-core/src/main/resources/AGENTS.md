# dragon-rider-core/src/main/resources

Classpath resources: versioned XML schemas and SQL scripts for the JDBC stores.

## Files
- `dragon-rider-1.2.0.xsd` - schema for features, groups, security, flipstrategy.
- `dragon-rider-1.3.0.xsd` - adds `custom-properties` and `property`.
- `dragon-rider-1.4.0.xsd` - adds the `dragon-rider` root and `properties`, property `description`.
- `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd` - identical in content to 1.4.0.
- `schema-ddl.sql` - tables `DRAGONRIDER_FEATURES`, `_ROLES`, `_CUSTOM_PROPERTIES`, `_PROPERTIES`, `_AUDIT`.
- `schema-ddl-db2.sql` - variant with unprefixed tables in schema `CONFIGURATION`.
- `schema-drop.sql` - drops the five default tables.

## Notes
- The DB2 script differs structurally: its `CUSTOM_PROPERTIES` primary key is `PROPERTY_ID` only, and `PROPERTIES` has an extra `FEAT_UID` column.
- Tests also load `schema-ddl.sql` and `schema-drop.sql`.
