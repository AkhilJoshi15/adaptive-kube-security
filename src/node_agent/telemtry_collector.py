class TelemetryCollector:
    """
    Collects aggregated telemetry from eBPF, network, and audit sources.
    """

    def collect(self):
        return {
            "syscall_score": 0.12,
            "network_score": 0.08,
            "audit_score": 0.05
        }
