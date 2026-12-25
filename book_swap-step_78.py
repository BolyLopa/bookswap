# === Stage 78: Кэш отчётов ===
# Project: BookSwap
from functools import wraps


def cache_report(func):
    cache = {}
    lock = _RLock()

    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (func.__name__, args, tuple(sorted(kwargs.items())))
        with lock:
            if key in cache:
                return cache[key]
            result = func(*args, **kwargs)
            cache[key] = result
            return result

    wrapper.invalidate = lambda: cache.clear()
    return wrapper


def invalidate_by_entity(entity_id):
    with cache_lock():
        cache_lock._cache.pop(entity_id, None)


def cache_lock():
    return cache_locks.get(id, _RLock())
