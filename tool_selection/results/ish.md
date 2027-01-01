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
        "mean_total_tokens": 821,
        "mean_prompt_tokens": 659,
        "mean_completion_tokens": 162,
        "mean_wall_ms": 2028.4,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          815.75,
          824.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          816.5,
          824.5
        ],
        "wall_ms_iqr": [
          1940.073,
          2129.231
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1944.366,
          2112.435
        ],
        "mean_model_latency_ms": 2019.807,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1934.501,
          2105.113
        ],
        "mean_framework_overhead_ms": 8.594,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          6.852,
          9.954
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
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 605.5,
        "mean_prompt_tokens": 537,
        "mean_completion_tokens": 68.5,
        "mean_wall_ms": 2204.642,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          602.5,
          607.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          602.5,
          607.0
        ],
        "wall_ms_iqr": [
          2101.007,
          2374.249
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2102.627,
          2357.847
        ],
        "mean_model_latency_ms": 2197.284,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2095.769,
          2350.758
        ],
        "mean_framework_overhead_ms": 7.358,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          6.857,
          8.126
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
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4915.5,
        "mean_prompt_tokens": 4435.8,
        "mean_completion_tokens": 479.8,
        "mean_wall_ms": 9647.579,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4791.5,
          5009.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4799.0,
          5001.5
        ],
        "wall_ms_iqr": [
          8379.452,
          11267.835
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          8426.553,
          10880.487
        ],
        "mean_model_latency_ms": 9620.21,
        "model_latency_ms_mean_bootstrap_95_ci": [
          8401.872,
          10852.032
        ],
        "mean_framework_overhead_ms": 27.369,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          24.681,
          30.056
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
