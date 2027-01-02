# deepagents

Benchmark: tool_selection

Repetitions: 4

```json
{
  "tool_selection": {
    "frameworks": [
      {
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 9811.8,
        "mean_prompt_tokens": 9468,
        "mean_completion_tokens": 343.8,
        "mean_wall_ms": 2527.72,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          9804.75,
          9818.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          9805.5,
          9818.0
        ],
        "wall_ms_iqr": [
          2214.447,
          2980.298
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2222.906,
          2906.002
        ],
        "mean_model_latency_ms": 2258.795,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2183.261,
          2355.632
        ],
        "mean_framework_overhead_ms": 268.925,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          39.645,
          667.697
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
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 9363,
        "mean_prompt_tokens": 9198,
        "mean_completion_tokens": 165,
        "mean_wall_ms": 1807.423,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          9363.0,
          9363.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          9363.0,
          9363.0
        ],
        "wall_ms_iqr": [
          1639.129,
          1975.286
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1644.425,
          1970.421
        ],
        "mean_model_latency_ms": 1776.033,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1609.057,
          1943.008
        ],
        "mean_framework_overhead_ms": 31.39,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          24.458,
          42.3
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
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 38884,
        "mean_prompt_tokens": 37459.5,
        "mean_completion_tokens": 1424.5,
        "mean_wall_ms": 9004.103,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          38576.25,
          39337.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          38586.5,
          39271.5
        ],
        "wall_ms_iqr": [
          8636.6,
          9512.105
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          8648.89,
          9499.816
        ],
        "mean_model_latency_ms": 8952.749,
        "model_latency_ms_mean_bootstrap_95_ci": [
          8597.311,
          9448.703
        ],
        "mean_framework_overhead_ms": 51.353,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          50.913,
          51.793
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
