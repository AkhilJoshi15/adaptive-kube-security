from abc import ABC, abstractmethod

class BaseModel(ABC):
    """
    Abstract interface for anomaly detection models.
    """

    @abstractmethod
    def score(self, features: dict) -> float:
        """
        Returns anomaly score in range [0, 1].
        """
        pass
