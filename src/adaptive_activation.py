class AdaptiveActivator:
    """
    Triggers ML models only when runtime risk exceeds threshold θ.
    """

    def __init__(self, threshold=0.65):
        self.threshold = threshold

    def activate(self, risk_score):
        return risk_score >= self.threshold
