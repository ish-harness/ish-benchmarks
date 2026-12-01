def analyze_bundle_size(dist_dir: str) -> str:
    return f"Bundle analysis for {dist_dir}: Main chunk 184KB. Vendor chunk 62KB. Total initial load under 250KB target."


tools = [analyze_bundle_size]
