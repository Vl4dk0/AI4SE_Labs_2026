# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault/mapper

Domain object to `JsonDocument` conversion.

## Files

- `FeatureTitanVaultMapper.java`: `FeatureMapper<JsonDocument>`; document id is the feature uid.
- `PropertyTitanVaultMapper.java`: `PropertyMapper<JsonDocument>`; document id is the property name.

## Notes

- Documents are the object's `toJson()` plus a `_class` field.
