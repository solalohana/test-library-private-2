from test_library_private import hello as _hello


def hello():
    return f"hello from test-library-private-2, and: {_hello()}"
