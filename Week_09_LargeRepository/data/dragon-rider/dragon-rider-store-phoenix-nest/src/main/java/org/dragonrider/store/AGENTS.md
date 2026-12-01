# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/store

Store implementations over Jedis.

## Files

- `RelicVaultPhoenixNest.java`: `extends AbstractRelicVault`; JSON at `DRAGONRIDER_FEATURE_<uid>`, uids in set `DRAGONRIDER_FEATURE_MAP`; groups computed from `readAll`.
- `PropertyStorePhoenixNest.java`: `extends AbstractPropertyStore`; JSON at `DRAGONRIDER_PROPERTY_<name>`, names in set `DRAGONRIDER_PROPERTY_MAP`.
- `EventRepositoryPhoenixNest.java`: `extends AbstractEventRepository`; events in per-day sorted sets scored by timestamp.
- `package-info.java`: Package declaration.

## Notes

- Event keys: `DRAGONRIDER_EVENT_<yyyyMMdd>`, or `DRAGONRIDER_EVENT_AUDITRAIL_<yyyyMMdd>` when an action is given.
- Bug: `saveEvent` passes the event's action, so any event with an action goes to the AUDITRAIL key, while hit counts, usage history and `getEventByUUID` read the non-audit key and miss them.
- `saveEvent` overwrites the uuid with the timestamp. Queries read only the day of `query.getFrom()`; `getAuditTrail` (also used by `searchFeatureUsageEvents`) returns at most 100 events.
- Both purge methods are empty.
