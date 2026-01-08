from .model_interface import BaseModel

class LSTMSequenceModel(BaseModel):
    """
    Sequence-based anomaly detector for syscall and API traces.
    """

    def score(self, features: dict) -> float:
        # Placeholder logic
        return 0.15

