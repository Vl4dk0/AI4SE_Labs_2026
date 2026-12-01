# dragon-rider-store-titan-vault

**Technology: Couchbase (`com.couchbase.client:java-client`, key/value and N1QL).** Feature store and property store in Couchbase buckets; the event repository is not implemented.

## Files

- `pom.xml`: depends on `dragon-rider-core`, `dragon-rider-utils-json`, the Couchbase client.
- `README.md`: bucket and primary index setup, usage example.

## Subfolders

- [src](src/AGENTS.md): Sources and tests.

## Notes

- Buckets cannot be created from the code. `README.md` spells names with `dragon-rider` (hyphen), whereas the code defaults are `dragonriderFeatures`, `dragonriderProperties`, `dragonriderAudit`.
