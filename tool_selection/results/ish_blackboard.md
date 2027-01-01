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
        "mean_total_tokens": 1744.2,
        "mean_prompt_tokens": 1583.8,
        "mean_completion_tokens": 160.5,
        "mean_wall_ms": 2427.813,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1739.25,
          1748.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1740.25,
          1748.0
        ],
        "wall_ms_iqr": [
          2190.121,
          2611.705
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2231.505,
          2595.93
        ],
        "mean_model_latency_ms": 2410.553,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2220.362,
          2572.575
        ],
        "mean_framework_overhead_ms": 17.26,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          11.143,
          27.696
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
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 1518.5,
        "mean_prompt_tokens": 1457.5,
        "mean_completion_tokens": 61,
        "mean_wall_ms": 2039.236,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1502.0,
          1527.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1502.0,
          1527.5
        ],
        "wall_ms_iqr": [
          1816.339,
          2390.241
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1820.548,
          2349.161
        ],
        "mean_model_latency_ms": 2030.356,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1812.033,
          2339.756
        ],
        "mean_framework_overhead_ms": 8.879,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          7.898,
          9.496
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
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 8110.2,
        "mean_prompt_tokens": 7665.8,
        "mean_completion_tokens": 444.5,
        "mean_wall_ms": 8411.135,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          8060.75,
          8151.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          8069.5,
          8151.0
        ],
        "wall_ms_iqr": [
          7657.437,
          9222.315
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          7694.326,
          9185.426
        ],
        "mean_model_latency_ms": 8379.565,
        "model_latency_ms_mean_bootstrap_95_ci": [
          7665.026,
          9152.234
        ],
        "mean_framework_overhead_ms": 31.569,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          29.633,
          33.506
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
