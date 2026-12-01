def check_clickhouse_parts(table_name: str) -> str:
    return f"ClickHouse Table '{table_name}': 12 active parts, 0 unmerged mutations, background merges running optimally."


tools = [check_clickhouse_parts]
