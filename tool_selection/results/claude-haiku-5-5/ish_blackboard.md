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
        "mean_total_tokens": 4652.2,
        "mean_prompt_tokens": 4302,
        "mean_completion_tokens": 350.2,
        "mean_wall_ms": 1747.58,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4651.0,
          4654.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4651.0,
          4654.0
        ],
        "wall_ms_iqr": [
          1679.077,
          1819.613
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1691.972,
          1806.471
        ],
        "mean_model_latency_ms": 1736.804,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1678.61,
          1794.999
        ],
        "mean_framework_overhead_ms": 10.775,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          4.707,
          18.441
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
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4197,
        "mean_prompt_tokens": 4032,
        "mean_completion_tokens": 165,
        "mean_wall_ms": 1208.654,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4197.0,
          4197.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4197.0,
          4197.0
        ],
        "wall_ms_iqr": [
          1168.3,
          1241.005
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          1168.7,
          1240.605
        ],
        "mean_model_latency_ms": 1200.875,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1152.362,
          1236.866
        ],
        "mean_framework_overhead_ms": 7.779,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          3.261,
          16.337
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
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 20386.2,
        "mean_prompt_tokens": 19064.5,
        "mean_completion_tokens": 1321.8,
        "mean_wall_ms": 7430.316,
        "mean_model_calls": 7,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          20197.75,
          20633.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          20212.5,
          20590.75
        ],
        "wall_ms_iqr": [
          6718.457,
          8287.935
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6781.925,
          8100.088
        ],
        "mean_model_latency_ms": 7417.599,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6768.822,
          8088.528
        ],
        "mean_framework_overhead_ms": 12.717,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          11.527,
          13.956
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
