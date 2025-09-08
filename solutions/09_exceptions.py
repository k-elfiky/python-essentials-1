def safe_int(s, default=None):
    try:
        return int(s)
    except (TypeError, ValueError):
        return default
