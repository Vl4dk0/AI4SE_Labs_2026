# dragon-rider-core/src/main/java/org/dragonrider/audit

Audit and monitoring: the event model and asynchronous publishing to an `EventRepository`.

## Files
- `Event.java` - audit record (uuid, timestamp, duration, hostName, source, user, name, type, action, value, customKeys); `toJson`; ordered by timestamp, then uuid.
- `EventBuilder.java` - fluent builder; the `DragonRider` constructor fills source and current user.
- `EventConstants.java` - action, target type, source and attribute name constants.
- `EventPublisher.java` - submits an `EventWorker` to a fixed thread pool (defaults: queue 100, 4 threads) or a supplied `ExecutorService`.
- `EventWorker.java` - `Callable<Boolean>` calling `saveEvent`, up to 3 attempts, 500 ms apart.
- `EventRejectedExecutionHandler.java` - waits 1 s and resubmits when the queue is full; static `mock` flag for tests.
- `PublisherThreadFactory.java` - non-daemon `dragonrider-monitoring-pool-*` threads.
- `EventQueryDefinition.java` - time window (default today) plus name/action/source/host filters; `match(Event)`.
- `EventSeries.java` - capacity-bounded `TreeSet<Event>`; `getAverageDuration`.
- `MutableHitCount.java` - mutable int counter.
- `package-info.java` - package Javadoc.

## Subfolders
- [`chart/AGENTS.md`](chart/AGENTS.md) - pie, bar and time-series chart beans.
- [`proxy/AGENTS.md`](proxy/AGENTS.md) - store decorators that emit events.
- [`repository/AGENTS.md`](repository/AGENTS.md) - event persistence and statistics.

## Notes
- `publish` blocks the caller until the worker finishes or the timeout (default 2000 ms) passes, and silently swallows every exception.
- `getAverageDuration` uses integer division and throws on an empty series.
- Publisher threads are non-daemon; `DragonRider.stop()` stops only a publisher it created itself.
