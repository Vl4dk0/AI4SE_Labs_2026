# dragon-rider-security-spring/src/test/java/org/dragonrider/security/test

Checks that features are allowed according to the authenticated user's roles.

## Files

- `FlipSecurityTests.java`: sets up a `ROLE_USER` context; `first` passes, `third` fails.
- `FlipSecurityTests2.java`: same under the Spring JUnit runner.

## Notes

- Both load `test-dragonrider-security-spring.xml` and the second `*applicationContext-dragonrider-security.xml`; the resource files are spelled `dragon-rider`.
- Class names end in `Tests`/`Tests2`, outside Surefire's default include patterns.
