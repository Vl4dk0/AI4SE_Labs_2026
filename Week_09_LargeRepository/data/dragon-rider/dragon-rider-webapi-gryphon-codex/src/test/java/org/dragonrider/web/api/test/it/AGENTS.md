# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/it

`JerseyTest` integration tests of the REST resources against an in-memory `DragonRider`.

## Files
- `AbstractWebResourceTestIT.java` - base: sample application, `TEST_FEATURES_FILE`, resource target helpers.
- `DRAGONRIDERResource2TestIT.java` - status and `check` endpoints.
- `FeatureResource2GetTestIT.java`, `FeatureResource2DeleteTestIT.java` - read, delete.
- `FeatureResource2PostTestIT.java` - enable/disable, roles, groups.
- `FeatureResource2PutCreateTestIT.java` - PUT create.
- `FeatureResource2PutUpdateAuth1TestIT.java`, `FeatureResource2PutUpdateAuth2TestIT.java` - PUT add/remove permission.
- `FeatureResource2PutUpdateGroup1TestIT.java`, `FeatureResource2PutUpdateGroup2TestIT.java` - PUT set/clear group.
- `FeaturesResource2TestIT.java` - list features.
- `GroupResourceTestIT.java` - read group; the other test methods only log TODO.
- `GroupsResourceGetTestIT.java` - list groups.
- `RelicVaultResource2TestIT.java` - store info.
- `SecuredDRAGONRIDERResourceTestIT.java` - API-key and Basic authentication.
- `SecuredJersey2Application.java` - application with authentication and authorization and test accounts.

## Subfolders
None.

## Notes
- In `SecuredDRAGONRIDERResourceTestIT` the read-only-key authorization test is `@Ignore`d and the security-context bridge tests are commented out.
