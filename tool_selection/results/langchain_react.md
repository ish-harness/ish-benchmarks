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
        "mean_total_tokens": 823.8,
        "mean_prompt_tokens": 660.5,
        "mean_completion_tokens": 163.2,
        "mean_wall_ms": 2317.676,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          813.5,
          834.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          815.0,
          832.5
        ],
        "wall_ms_iqr": [
          2170.797,
          2422.612
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2183.468,
          2410.062
        ],
        "mean_model_latency_ms": 2298.591,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2163.769,
          2392.073
        ],
        "mean_framework_overhead_ms": 19.085,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          17.753,
          20.172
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
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 596,
        "mean_prompt_tokens": 532.8,
        "mean_completion_tokens": 63.2,
        "mean_wall_ms": 2375.857,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          592.5,
          598.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          592.5,
          598.5
        ],
        "wall_ms_iqr": [
          1940.998,
          2878.577
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1958.183,
          2861.391
        ],
        "mean_model_latency_ms": 2358.161,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1940.946,
          2843.672
        ],
        "mean_framework_overhead_ms": 17.696,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          17.011,
          18.401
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
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4639.8,
        "mean_prompt_tokens": 4170.2,
        "mean_completion_tokens": 469.5,
        "mean_wall_ms": 8485.054,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4632.5,
          4649.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4633.0,
          4647.5
        ],
        "wall_ms_iqr": [
          8053.397,
          9070.495
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          8075.551,
          8964.789
        ],
        "mean_model_latency_ms": 8441.574,
        "model_latency_ms_mean_bootstrap_95_ci": [
          8031.687,
          8921.578
        ],
        "mean_framework_overhead_ms": 43.48,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          43.063,
          44.148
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
