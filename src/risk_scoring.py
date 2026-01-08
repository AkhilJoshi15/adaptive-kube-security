class RiskScorer:
    """
    Implements Equation (1) from the paper:
    Rt = αSt + βNt + γKt
    """

    def __init__(self, alpha=0.4, beta=0.3, gamma=0.3):
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma

    def compute(self, syscall_score, network_score, audit_score):
        return (
            self.alpha * syscall_score +
            self.beta * network_score +
            self.gamma * audit_score
        )
