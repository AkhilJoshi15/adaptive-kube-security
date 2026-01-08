class AuditLogParser:
    """
    Parses Kubernetes audit events and extracts risk signals.
    """

    def parse(self, event):
        if event.get("verb") in ["create", "patch"] and "clusterrolebinding" in event.get("objectRef", {}).get("resource", ""):
            return 0.7
        return 0.0
