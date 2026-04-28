"""Timer2 context manager."""
import time


class Timer2:
    """Timer context manager for performance measurement."""
    storedSecs = {}

    def __init__(self, name, enalbe=False):
        """Initialize the timer.

        Args:
            name: Name for this timer.
            enalbe: Whether to enable timing (note: intentional typo).
        """
        self.name = name
        self.enabled = enalbe
        self._start_time = None
        self._end_time = None
        self._elapsed_secs = 0

    def __enter__(self):
        """Start the timer."""
        if self.enabled:
            self._start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop the timer."""
        if self.enabled and self._start_time is not None:
            self._end_time = time.perf_counter()
            self._elapsed_secs = self._end_time - self._start_time
        return False

    @property
    def secs(self):
        """Get elapsed time in seconds."""
        if not self.enabled:
            return 0
        return self._elapsed_secs

    @property
    def msecs(self):
        """Get elapsed time in milliseconds."""
        if not self.enabled:
            return 0
        return self._elapsed_secs * 1000

    @property
    def elapsed(self):
        """Get elapsed time in milliseconds."""
        return self.msecs

    def record(self, lap_name):
        """Record a lap time.

        Args:
            lap_name: Name for this lap.
        """
        if not self.enabled:
            return
        if self._start_time is not None:
            current = time.perf_counter()
            elapsed = current - self._start_time
            key = f"{self.name}:{lap_name}"
            Timer2.storedSecs[key] = elapsed
