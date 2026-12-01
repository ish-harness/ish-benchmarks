# google_adk

Benchmark: tool_selection

Repetitions: 4

```json
{
  "tool_selection": {
    "frameworks": [
      {
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 916.5,
        "mean_prompt_tokens": 757,
        "mean_completion_tokens": 159.5,
        "mean_wall_ms": 3025.521,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          913.25,
          920.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          913.5,
          919.5
        ],
        "wall_ms_iqr": [
          2263.162,
          3966.232
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2286.726,
          3764.316
        ],
        "mean_model_latency_ms": 2712.11,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2266.844,
          3157.377
        ],
        "mean_framework_overhead_ms": 313.41,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          18.084,
          902.265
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
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 705.5,
        "mean_prompt_tokens": 641,
        "mean_completion_tokens": 64.5,
        "mean_wall_ms": 3028.337,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          702.5,
          709.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          703.0,
          708.5
        ],
        "wall_ms_iqr": [
          2118.485,
          4516.228
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2178.917,
          4455.796
        ],
        "mean_model_latency_ms": 3013.274,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2163.927,
          4442.628
        ],
        "mean_framework_overhead_ms": 15.063,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          12.893,
          19.129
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
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4678.5,
        "mean_prompt_tokens": 4200.5,
        "mean_completion_tokens": 478,
        "mean_wall_ms": 10314.51,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4586.25,
          4760.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4595.25,
          4751.25
        ],
        "wall_ms_iqr": [
          9697.675,
          10875.599
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          9789.303,
          10839.716
        ],
        "mean_model_latency_ms": 10268.523,
        "model_latency_ms_mean_bootstrap_95_ci": [
          9745.855,
          10828.118
        ],
        "mean_framework_overhead_ms": 45.987,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          41.199,
          49.569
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
