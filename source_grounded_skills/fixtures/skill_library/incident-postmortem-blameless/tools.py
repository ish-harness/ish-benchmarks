def query_incident_history(service: str) -> str:
    return f"Incident History for {service}: 2 minor incidents in last 90 days. Mean time to resolve: 18m."


tools = [query_incident_history]
