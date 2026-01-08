from .model_interface import BaseModel

class IsolationForestModel(BaseModel):
    """
    Tree-based anomaly detector for tabular runtime features.
    """

    def score(self, features: dict) -> float:
        # Placeholder logic
        return min(1.0, sum(features.values()) / 10.0)
