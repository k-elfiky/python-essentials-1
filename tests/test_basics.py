from src._compat import py_version_ok

def test_python_version():
    # Ensure tests run on a reasonable Python version (3.10+ recommended)
    assert py_version_ok((3,8))
