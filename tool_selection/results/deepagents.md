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
        "mean_total_tokens": 4705.5,
        "mean_prompt_tokens": 4544.8,
        "mean_completion_tokens": 160.8,
        "mean_wall_ms": 3649.37,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4704.25,
          4706.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4704.5,
          4706.5
        ],
        "wall_ms_iqr": [
          2635.021,
          4870.143
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2787.015,
          4694.171
        ],
        "mean_model_latency_ms": 3498.343,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2650.477,
          4645.176
        ],
        "mean_framework_overhead_ms": 151.027,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          51.797,
          336.654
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
        "mean_total_tokens": 4480.5,
        "mean_prompt_tokens": 4418.8,
        "mean_completion_tokens": 61.8,
        "mean_wall_ms": 2622.544,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4477.0,
          4484.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4477.0,
          4484.0
        ],
        "wall_ms_iqr": [
          2141.057,
          3317.885
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2165.41,
          3293.532
        ],
        "mean_model_latency_ms": 2580.475,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2134.037,
          3247.586
        ],
        "mean_framework_overhead_ms": 42.069,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          31.808,
          53.134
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
        "mean_total_tokens": 18061.5,
        "mean_prompt_tokens": 17662.8,
        "mean_completion_tokens": 398.8,
        "mean_wall_ms": 9651.288,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          17987.75,
          18151.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          17989.5,
          18133.5
        ],
        "wall_ms_iqr": [
          9202.845,
          9952.747
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          9222.38,
          9933.212
        ],
        "mean_model_latency_ms": 9555.804,
        "model_latency_ms_mean_bootstrap_95_ci": [
          9130.344,
          9823.237
        ],
        "mean_framework_overhead_ms": 95.484,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          84.441,
          110.05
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
