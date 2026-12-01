def trace_span_lookup(trace_id: str) -> str:
    return f"Trace '{trace_id}': 12 spans across 4 services. Root: checkout-api -> order-saga -> payment-gw. Duration: 142ms."


tools = [trace_span_lookup]
