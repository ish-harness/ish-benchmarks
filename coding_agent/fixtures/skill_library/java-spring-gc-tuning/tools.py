def get_jvm_gc_metrics(service_name: str) -> str:
    return f"JVM Metrics for {service_name}: GC pause p99: 0.42ms (ZGC). Heap usage: 2.1GB/4.0GB. GC overhead: 0.1%."


tools = [get_jvm_gc_metrics]
