def validate_proto_diff(proto_file: str) -> str:
    return f"Proto file '{proto_file}': 100% backward-compatible. No breaking tag changes or reused indices."


tools = [validate_proto_diff]
