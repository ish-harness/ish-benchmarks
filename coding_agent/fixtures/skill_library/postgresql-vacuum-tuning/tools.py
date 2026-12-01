def query_dead_tuples(table_name: str) -> str:
    return f"Table {table_name}: dead_tuples=412,091 (bloat ratio 18.4%), last_autovacuum=22m ago, status=HEALTHY"


tools = [query_dead_tuples]
