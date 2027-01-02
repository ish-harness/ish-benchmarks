# ish

Benchmark: tool_selection

Repetitions: 4

```json
{
  "tool_selection": {
    "frameworks": [
      {
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 2487.8,
        "mean_prompt_tokens": 2144,
        "mean_completion_tokens": 343.8,
        "mean_wall_ms": 1751.595,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          2481.0,
          2491.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          2481.25,
          2491.5
        ],
        "wall_ms_iqr": [
          1720.234,
          1794.351
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1723.047,
          1791.538
        ],
        "mean_model_latency_ms": 1737.623,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1696.905,
          1782.575
        ],
        "mean_framework_overhead_ms": 13.972,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          4.779,
          26.142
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
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 2039,
        "mean_prompt_tokens": 1874,
        "mean_completion_tokens": 165,
        "mean_wall_ms": 1174.485,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          2039.0,
          2039.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          2039.0,
          2039.0
        ],
        "wall_ms_iqr": [
          1103.887,
          1242.074
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1112.2,
          1236.77
        ],
        "mean_model_latency_ms": 1171.624,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1109.244,
          1234.004
        ],
        "mean_framework_overhead_ms": 2.861,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          2.586,
          3.042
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
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 13209,
        "mean_prompt_tokens": 11867,
        "mean_completion_tokens": 1342,
        "mean_wall_ms": 7684.757,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          12950.75,
          13452.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          12951.0,
          13452.5
        ],
        "wall_ms_iqr": [
          7346.62,
          8080.958
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          7368.899,
          8058.68
        ],
        "mean_model_latency_ms": 7675.972,
        "model_latency_ms_mean_bootstrap_95_ci": [
          7360.022,
          8049.93
        ],
        "mean_framework_overhead_ms": 8.784,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          8.639,
          8.88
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
