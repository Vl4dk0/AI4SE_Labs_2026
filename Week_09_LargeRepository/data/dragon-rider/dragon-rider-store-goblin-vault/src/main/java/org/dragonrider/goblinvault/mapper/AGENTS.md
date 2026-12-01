# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/mapper

Converts domain objects to `Put` and `Result` back to domain objects.

## Files

- `GoblinVaultFeatureMapper.java`: `implements FeatureMapper<Put>`; each custom property is a JSON column in family `p`.
- `GoblinVaultPropertyMapper.java`: `implements PropertyMapper<Put>`; columns `UID`, `CLAZZ`, `VALUE`, `DESCRIPTION`, `FIXEDVALUES`.
- `GoblinVaultEventMapper.java`: `implements EventMapper<Put>`; one column per event field in family `evt`.

## Notes

- `fromStore(Put)` throws `NotImplementedException`; reading uses `fromStore(Result)`.
