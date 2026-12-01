def get_chaos_experiment_status(exp_name: str) -> str:
    return f"Experiment '{exp_name}': Completed. Blast radius respected. Target recovered in 4.2s."


tools = [get_chaos_experiment_status]
