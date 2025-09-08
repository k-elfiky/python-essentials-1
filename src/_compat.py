def py_version_ok(min_version=(3, 8)):
    import sys
    return tuple(sys.version_info[:2]) >= min_version
