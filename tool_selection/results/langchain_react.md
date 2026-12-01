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
        "mean_total_tokens": 820.5,
        "mean_prompt_tokens": 658.8,
        "mean_completion_tokens": 161.8,
        "mean_wall_ms": 2955.849,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          814.75,
          829.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          814.75,
          829.75
        ],
        "wall_ms_iqr": [
          2619.554,
          3278.669
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2666.51,
          3245.186
        ],
        "mean_model_latency_ms": 2936.09,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2647.812,
          3224.368
        ],
        "mean_framework_overhead_ms": 19.758,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          17.34,
          21.136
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
        "mean_total_tokens": 603.5,
        "mean_prompt_tokens": 535.8,
        "mean_completion_tokens": 67.8,
        "mean_wall_ms": 2059.793,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          599.5,
          607.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          600.0,
          607.0
        ],
        "wall_ms_iqr": [
          1879.975,
          2229.669
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1913.171,
          2206.416
        ],
        "mean_model_latency_ms": 2039.525,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1891.89,
          2187.159
        ],
        "mean_framework_overhead_ms": 20.269,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          17.876,
          22.214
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
        "mean_total_tokens": 4614.5,
        "mean_prompt_tokens": 4149.2,
        "mean_completion_tokens": 465.2,
        "mean_wall_ms": 11294.64,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4523.5,
          4694.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4537.0,
          4692.0
        ],
        "wall_ms_iqr": [
          9907.766,
          12898.149
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          9912.349,
          12893.567
        ],
        "mean_model_latency_ms": 11243.551,
        "model_latency_ms_mean_bootstrap_95_ci": [
          9861.19,
          12843.091
        ],
        "mean_framework_overhead_ms": 51.089,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          50.476,
          51.731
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
