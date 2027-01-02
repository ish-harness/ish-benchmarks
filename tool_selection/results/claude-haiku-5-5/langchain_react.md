# langchain_react

Benchmark: tool_selection

Repetitions: 4

```json
{
  "tool_selection": {
    "frameworks": [
      {
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 2483,
        "mean_prompt_tokens": 2144,
        "mean_completion_tokens": 339,
        "mean_wall_ms": 1716.452,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          2483.0,
          2483.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          2483.0,
          2483.0
        ],
        "wall_ms_iqr": [
          1678.265,
          1740.474
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1680.563,
          1738.721
        ],
        "mean_model_latency_ms": 1701.086,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1668.087,
          1725.867
        ],
        "mean_framework_overhead_ms": 15.366,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          9.418,
          21.313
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
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 2039,
        "mean_prompt_tokens": 1874,
        "mean_completion_tokens": 165,
        "mean_wall_ms": 1685.846,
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
          1418.019,
          2005.8
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1438.041,
          1933.651
        ],
        "mean_model_latency_ms": 1677.283,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1429.391,
          1925.175
        ],
        "mean_framework_overhead_ms": 8.563,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          8.392,
          8.659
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
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 13083.2,
        "mean_prompt_tokens": 11747.5,
        "mean_completion_tokens": 1335.8,
        "mean_wall_ms": 7778.847,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          12834.5,
          13228.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          12835.75,
          13227.5
        ],
        "wall_ms_iqr": [
          7371.939,
          8155.945
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          7427.274,
          8130.421
        ],
        "mean_model_latency_ms": 7757.496,
        "model_latency_ms_mean_bootstrap_95_ci": [
          7406.106,
          8108.885
        ],
        "mean_framework_overhead_ms": 21.352,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          21.141,
          21.536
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
