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
        "mean_total_tokens": 918.2,
        "mean_prompt_tokens": 757,
        "mean_completion_tokens": 161.2,
        "mean_wall_ms": 3378.39,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          916.5,
          919.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          916.75,
          919.5
        ],
        "wall_ms_iqr": [
          2270.847,
          5225.895
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2278.253,
          5218.49
        ],
        "mean_model_latency_ms": 2589.43,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2252.591,
          2902.684
        ],
        "mean_framework_overhead_ms": 788.961,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          25.07,
          2316.003
        ]
      }
    ],
    "winner": null,
    "wall_latency_winner": "ish",
    "model_latency_winner": "ish",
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
        "mean_total_tokens": 703.5,
        "mean_prompt_tokens": 641,
        "mean_completion_tokens": 62.5,
        "mean_wall_ms": 2396.827,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          700.75,
          706.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          700.75,
          706.75
        ],
        "wall_ms_iqr": [
          2233.067,
          2533.551
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2268.876,
          2524.778
        ],
        "mean_model_latency_ms": 2372.204,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2244.243,
          2500.164
        ],
        "mean_framework_overhead_ms": 24.623,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          24.296,
          24.941
        ]
      }
    ],
    "winner": "langchain_react",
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
        "mean_total_tokens": 4713.5,
        "mean_prompt_tokens": 4198.8,
        "mean_completion_tokens": 514.8,
        "mean_wall_ms": 8817.102,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4572.25,
          4819.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4597.0,
          4812.5
        ],
        "wall_ms_iqr": [
          7606.896,
          9945.918
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          7724.817,
          9909.387
        ],
        "mean_model_latency_ms": 8746.839,
        "model_latency_ms_mean_bootstrap_95_ci": [
          7655.149,
          9838.529
        ],
        "mean_framework_overhead_ms": 70.263,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          67.95,
          72.576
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
