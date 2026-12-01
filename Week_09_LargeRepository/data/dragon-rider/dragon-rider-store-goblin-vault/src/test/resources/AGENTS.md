# dragon-rider-store-goblin-vault/src/test/resources

Fixture data and an HBase site file.

## Files

- `dragon-rider.xml`: Sample features and properties.
- `goblin-vault-site.xml`: HBase-style site configuration (cluster mode, ZooKeeper quorum and port).

## Notes

- `goblin-vault-site.xml` spells keys `goblin-vault.*`, unlike the `goblinvault.*` constants in the code; the tests do not load it.
