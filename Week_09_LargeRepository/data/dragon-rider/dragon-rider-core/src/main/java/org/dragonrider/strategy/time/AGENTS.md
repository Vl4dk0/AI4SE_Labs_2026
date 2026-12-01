# dragon-rider-core/src/main/java/org/dragonrider/strategy/time

Time-based strategies.

## Files
- `ReleaseDateFlipStrategy.java` - on after `releaseDate` (`yyyy-MM-dd-HH:mm`).
- `OfficeHourStrategy.java` - weekly intervals (`monday`..`sunday`, e.g. `09:00-12:00,14:00-18:00`), `publicHolidays` (`yyyy-MM-dd,...`), `specialOpenings` (`[intervals]@date;...`).
- `HourInterval.java` - one `HH:mm-HH:mm` interval.
- `package-info.java` - package Javadoc.

## Notes
- Precedence: special opening, then public holiday (off), then weekday table.
- A context entry `overridedDate` (a `Calendar`) replaces "now" in `OfficeHourStrategy` only.
- Interval bounds are exclusive; reversed bounds are swapped, so overnight intervals are not supported.
- `HourInterval.matches` mutates its fields and the date formats are static: not thread-safe.
