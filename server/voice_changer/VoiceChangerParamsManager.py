"""VoiceChangerParamsManager singleton."""


class VoiceChangerParamsManager:
    """Singleton manager for VoiceChangerParams."""
    _instance = None

    def __init__(self):
        """Initialize the manager with no params."""
        self._params = None

    @classmethod
    def get_instance(cls):
        """Get the singleton instance.

        Returns:
            The singleton VoiceChangerParamsManager instance.
        """
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    @property
    def params(self):
        """Get the current params.

        Returns:
            The VoiceChangerParams instance, or None if not set.
        """
        return self._params

    def setParams(self, params):
        """Set the params.

        Args:
            params: The VoiceChangerParams instance to store.
        """
        self._params = params
