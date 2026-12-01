# dragon-rider-core/src/main/java/org/dragonrider/strategy

Built-in `ToggleDoctrine` implementations.

## Files
- `RevolvingDoctrine.java` - abstract base: stores init params, `assertRequiredParameter`, `toJson`.
- `ClientFilterStrategy.java` - on when context `clientHostName` is in `grantedClients`; throws if the context lacks it.
- `WhiteListStrategy.java` - same behaviour as `ClientFilterStrategy`.
- `BlackListStrategy.java` - negation of `ClientFilterStrategy`.
- `ServerFilterStrategy.java` - on when `serverHostName` (context, else local host name) is in `grantedServers`.
- `PonderationStrategy.java` - random, with probability `weight` (0..1, default 0.5).
- `DarkLaunchStrategy.java` - `PonderationStrategy` under another name.
- `package-info.java` - package Javadoc.

## Subfolders
- [`el/AGENTS.md`](el/AGENTS.md) - boolean expressions over other features.
- [`time/AGENTS.md`](time/AGENTS.md) - release date and office hours.

## Notes
- Client and server lists are comma-separated. Entries are trimmed by the String constructors but not by `init` (XML/JDBC loading).
