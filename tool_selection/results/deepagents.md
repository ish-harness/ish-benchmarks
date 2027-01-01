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
        "mean_total_tokens": 4704.5,
        "mean_prompt_tokens": 4544.5,
        "mean_completion_tokens": 160,
        "mean_wall_ms": 3145.012,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4701.25,
          4710.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4701.25,
          4710.25
        ],
        "wall_ms_iqr": [
          2501.169,
          4001.917
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2515.751,
          3987.335
        ],
        "mean_model_latency_ms": 2722.002,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2452.908,
          2884.036
        ],
        "mean_framework_overhead_ms": 423.011,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          48.56,
          1170.401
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
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4482.5,
        "mean_prompt_tokens": 4419.8,
        "mean_completion_tokens": 62.8,
        "mean_wall_ms": 2271.727,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4479.5,
          4485.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4480.0,
          4485.0
        ],
        "wall_ms_iqr": [
          2116.715,
          2455.266
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2138.066,
          2433.915
        ],
        "mean_model_latency_ms": 2224.209,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2090.3,
          2386.113
        ],
        "mean_framework_overhead_ms": 47.517,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          46.425,
          48.274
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
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 18079.8,
        "mean_prompt_tokens": 17661.5,
        "mean_completion_tokens": 418.2,
        "mean_wall_ms": 10693.569,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          17963.25,
          18158.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          17975.5,
          18153.0
        ],
        "wall_ms_iqr": [
          10036.275,
          11647.188
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          10073.604,
          11522.696
        ],
        "mean_model_latency_ms": 10568.834,
        "model_latency_ms_mean_bootstrap_95_ci": [
          9978.541,
          11340.562
        ],
        "mean_framework_overhead_ms": 124.735,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          92.775,
          183.546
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
