class AlertManager:
    """
    Emits alerts to external systems (SIEM, Prometheus, logs).
    """

    def send(self, risk_score, details):
        print(f"[ALERT] Risk={risk_score:.2f} Details={details}")
