def inspect_index_shards(index_pattern: str) -> str:
    return f"Index '{index_pattern}': 5 primary shards, 1 replica. Avg shard size: 28.4GB. Heap usage: 42%."


tools = [inspect_index_shards]
