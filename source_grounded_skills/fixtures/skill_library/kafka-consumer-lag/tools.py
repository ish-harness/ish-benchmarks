def get_kafka_consumer_lag(group_id: str) -> str:
    return f"Group '{group_id}': total_lag=1,240 messages across 24 partitions. Partition 4 has highest lag (310 msgs)."


tools = [get_kafka_consumer_lag]
