def get_pool_saturation() -> str:
    return "PgBouncer Saturation: active_clients=384, max_clients=5000, server_pools_in_use=48/50 (96% utilization)"


tools = [get_pool_saturation]
