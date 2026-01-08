from src.risk_scoring import RiskScorer

def test_risk_score_computation():
    scorer = RiskScorer()
    risk = scorer.compute(1.0, 0.0, 0.0)
    assert risk == 0.4
