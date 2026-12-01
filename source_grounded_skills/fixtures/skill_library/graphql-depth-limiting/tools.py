def test_graphql_query_cost(query_str: str) -> str:
    return "GraphQL Query Cost: Depth=4 (max=6), Complexity=180 (max=1000). Allowed."


tools = [test_graphql_query_cost]
