class EnsembleFusion:
    """
    Combines anomaly scores from multiple models using weighted fusion.
    """

    def __init__(self, weights=None):
        self.weights = weights or {
            "iforest": 0.5,
            "lstm": 0.5
        }

    def fuse(self, scores: dict) -> float:
        return sum(scores[k] * self.weights.get(k, 0) for k in scores)

