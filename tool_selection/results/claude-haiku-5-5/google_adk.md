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
        "mean_total_tokens": 2775.5,
        "mean_prompt_tokens": 2436,
        "mean_completion_tokens": 339.5,
        "mean_wall_ms": 2806.535,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          2770.0,
          2781.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          2770.0,
          2781.0
        ],
        "wall_ms_iqr": [
          2202.807,
          3851.607
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2230.592,
          3812.093
        ],
        "mean_model_latency_ms": 2210.945,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2044.601,
          2370.486
        ],
        "mean_framework_overhead_ms": 595.59,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          7.445,
          1765.8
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
        "mean_total_tokens": 2347,
        "mean_prompt_tokens": 2182,
        "mean_completion_tokens": 165,
        "mean_wall_ms": 1690.26,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          2347.0,
          2347.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          2347.0,
          2347.0
        ],
        "wall_ms_iqr": [
          1388.246,
          1986.065
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1435.18,
          1945.339
        ],
        "mean_model_latency_ms": 1683.711,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1428.968,
          1938.453
        ],
        "mean_framework_overhead_ms": 6.549,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          4.98,
          8.128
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
        "mean_total_tokens": 13927.2,
        "mean_prompt_tokens": 12906,
        "mean_completion_tokens": 1021.2,
        "mean_wall_ms": 9125.93,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          13805.5,
          14055.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          13821.0,
          14033.5
        ],
        "wall_ms_iqr": [
          8888.868,
          9460.421
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          8909.161,
          9440.128
        ],
        "mean_model_latency_ms": 9108.743,
        "model_latency_ms_mean_bootstrap_95_ci": [
          8888.689,
          9424.451
        ],
        "mean_framework_overhead_ms": 17.187,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          15.411,
          20.517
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
