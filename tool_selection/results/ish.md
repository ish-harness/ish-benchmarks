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
        "mean_total_tokens": 813.5,
        "mean_prompt_tokens": 650,
        "mean_completion_tokens": 163.5,
        "mean_wall_ms": 3867.723,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          808.25,
          819.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          808.5,
          819.5
        ],
        "wall_ms_iqr": [
          2265.995,
          6667.38
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2318.347,
          6615.028
        ],
        "mean_model_latency_ms": 3862.499,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2312.167,
          6610.142
        ],
        "mean_framework_overhead_ms": 5.223,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          3.838,
          6.165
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
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 597.5,
        "mean_prompt_tokens": 530,
        "mean_completion_tokens": 67.5,
        "mean_wall_ms": 2491.205,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          595.0,
          600.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          595.0,
          600.0
        ],
        "wall_ms_iqr": [
          1852.18,
          3477.2
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1906.088,
          3423.293
        ],
        "mean_model_latency_ms": 2485.944,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1900.28,
          3418.025
        ],
        "mean_framework_overhead_ms": 5.261,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          4.16,
          6.177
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
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4605.2,
        "mean_prompt_tokens": 4146.5,
        "mean_completion_tokens": 458.8,
        "mean_wall_ms": 11365.52,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4578.0,
          4620.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4578.0,
          4620.75
        ],
        "wall_ms_iqr": [
          8013.047,
          16490.729
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          8280.323,
          16101.776
        ],
        "mean_model_latency_ms": 11353.145,
        "model_latency_ms_mean_bootstrap_95_ci": [
          8268.271,
          16087.968
        ],
        "mean_framework_overhead_ms": 12.374,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          11.337,
          13.525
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
