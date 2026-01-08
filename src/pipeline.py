from risk_scoring import RiskScorer
from adaptive_activation import AdaptiveActivator
from ebpf_telemetry_stub import collect_telemetry
from ml_models_stub import isolation_forest

def run_pipeline():
    telemetry = collect_telemetry()

    scorer = RiskScorer()
    risk = scorer.compute(
        telemetry["syscall_score"],
        telemetry["network_score"],
        telemetry["audit_score"]
    )

    activator = AdaptiveActivator()

    if activator.activate(risk):
        return isolation_forest(telemetry)

    return None
