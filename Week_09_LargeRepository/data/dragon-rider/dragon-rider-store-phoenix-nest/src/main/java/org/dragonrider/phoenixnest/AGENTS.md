# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/phoenixnest

Connection pool wrapper and Redis key names.

## Files

- `PhoenixNestConnection.java`: Lazily builds a `JedisPool` (host, port, optional password/SSL) or accepts any `Pool<Jedis>`.
- `PhoenixNestContants.java`: (sic) Key prefixes `KEY_FEATURE`, `KEY_PROPERTY`, `KEY_EVENT`, index sets `*_MAP`, `DEFAULT_TTL`.
- `package-info.java`: Package declaration.

## Notes

- `phoenixnestPoolMaxTotal` is never applied to the `JedisPoolConfig`.
- Lazy pool creation in `getJedis` is not synchronized.
