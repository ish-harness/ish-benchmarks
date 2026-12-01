def check_dns_propagation(domain: str) -> str:
    return f"DNS '{domain}': Health status HEALTHY across all 8 global probe locations. Current active target: primary-us-east-1."


tools = [check_dns_propagation]
