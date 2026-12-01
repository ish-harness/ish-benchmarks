# ish_blackboard

Benchmark: tool_selection

Repetitions: 4

```json
{
  "tool_selection": {
    "frameworks": [
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 1667.5,
        "mean_prompt_tokens": 1506,
        "mean_completion_tokens": 161.5,
        "mean_wall_ms": 3131.463,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1665.25,
          1670.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1665.5,
          1669.75
        ],
        "wall_ms_iqr": [
          2572.203,
          4026.425
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2591.813,
          3944.062
        ],
        "mean_model_latency_ms": 3048.729,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2586.146,
          3709.003
        ],
        "mean_framework_overhead_ms": 82.734,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          5.667,
          235.326
        ]
      }
    ],
    "winner": null,
    "wall_latency_winner": null,
    "model_latency_winner": null,
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. A winner must pass all runs and have a non-overlapping bootstrap 95% mean-interval on the primary metric; overlapping intervals mean no clear winner."
  },
  "irrelevant_tool_typed_argument": {
    "frameworks": [
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 1451.8,
        "mean_prompt_tokens": 1386,
        "mean_completion_tokens": 65.8,
        "mean_wall_ms": 2249.698,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1451.25,
          1452.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1451.25,
          1452.0
        ],
        "wall_ms_iqr": [
          1892.298,
          2710.44
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1942.91,
          2659.33
        ],
        "mean_model_latency_ms": 2243.878,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1938.042,
          2653.839
        ],
        "mean_framework_overhead_ms": 5.82,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          4.747,
          7.345
        ]
      }
    ],
    "winner": null,
    "wall_latency_winner": null,
    "model_latency_winner": null,
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. A winner must pass all runs and have a non-overlapping bootstrap 95% mean-interval on the primary metric; overlapping intervals mean no clear winner."
  },
  "multi_turn_inventory_action": {
    "frameworks": [
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 7650,
        "mean_prompt_tokens": 7203,
        "mean_completion_tokens": 447,
        "mean_wall_ms": 9148.055,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          7588.75,
          7706.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          7595.25,
          7699.75
        ],
        "wall_ms_iqr": [
          8302.963,
          10168.761
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          8428.058,
          10021.665
        ],
        "mean_model_latency_ms": 9134.88,
        "model_latency_ms_mean_bootstrap_95_ci": [
          8415.23,
          10008.18
        ],
        "mean_framework_overhead_ms": 13.175,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          12.532,
          13.712
        ]
      }
    ],
    "winner": null,
    "wall_latency_winner": null,
    "model_latency_winner": null,
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. A winner must pass all runs and have a non-overlapping bootstrap 95% mean-interval on the primary metric; overlapping intervals mean no clear winner."
  }
}
```
