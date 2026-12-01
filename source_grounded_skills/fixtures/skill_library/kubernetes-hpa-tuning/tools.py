def inspect_hpa_config(deployment_name: str) -> str:
    return f"HPA for {deployment_name}: min=3, max=30, target_cpu=70%, current_replicas=5, status=HEALTHY"


tools = [inspect_hpa_config]
