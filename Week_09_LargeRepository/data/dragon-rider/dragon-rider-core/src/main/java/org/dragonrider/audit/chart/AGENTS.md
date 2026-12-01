# dragon-rider-core/src/main/java/org/dragonrider/audit/chart

Serializable chart beans built from audit statistics, with hand-written JSON output.

## Files
- `AbstractChart.java` - base with `title`.
- `Serie.java` - labelled value with a hex color (without `#`).
- `PieChart.java` - list of `Serie<Integer>` sectors.
- `BarChart.java` - list of `Serie<Integer>` bars.
- `TimeSeriesChart.java` - time slots (seconds, minutes, hours or days by `TimeUnit`) and per-feature counts; `addEvent`.
- `package-info.java` - package Javadoc.

## Notes
- `PieChart`/`BarChart` expose `toJson()`; `TimeSeriesChart` produces its JSON in `toString()`. Strings are not escaped.
- Slot values live in a `HashMap`, so the order of `serieValues` does not follow the order of `slots`.
