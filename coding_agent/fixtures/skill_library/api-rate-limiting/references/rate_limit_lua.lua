local key = KEYS[1]
local limit = tonumber(ARGV[1])
local current = redis.call('get', key) or 0
if tonumber(current) < limit then
    redis.call('incr', key)
    redis.call('expire', key, 60)
    return 1
else
    return 0
end