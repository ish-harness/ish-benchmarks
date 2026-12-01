def get_client_rate_status(client_ip: str) -> str:
    return f"Client '{client_ip}': 42/100 requests used in current window. Limit reset in 18s."


tools = [get_client_rate_status]
