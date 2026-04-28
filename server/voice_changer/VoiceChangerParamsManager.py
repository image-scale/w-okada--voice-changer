"""VoiceChangerParamsManager singleton."""


class VoiceChangerParamsManager:
    """Singleton manager for VoiceChangerParams."""
    _instance = None

    @classmethod
    def get_instance(cls):
        raise NotImplementedError

    @property
    def params(self):
        raise NotImplementedError

    def setParams(self, params):
        raise NotImplementedError
