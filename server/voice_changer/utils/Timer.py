"""Timer2 context manager."""


class Timer2:
    """Timer context manager for performance measurement."""
    storedSecs = {}

    def __init__(self, name, enalbe=False):
        raise NotImplementedError

    def __enter__(self):
        raise NotImplementedError

    def __exit__(self, exc_type, exc_val, exc_tb):
        raise NotImplementedError

    @property
    def secs(self):
        raise NotImplementedError

    @property
    def msecs(self):
        raise NotImplementedError

    @property
    def elapsed(self):
        raise NotImplementedError

    def record(self, lap_name):
        raise NotImplementedError
