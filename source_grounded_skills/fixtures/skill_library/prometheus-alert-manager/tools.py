def evaluate_promql(query: str) -> str:
    return f"PromQL '{query}': Result: 0.012 (1.2% error rate, within 5% error budget threshold)"


tools = [evaluate_promql]
