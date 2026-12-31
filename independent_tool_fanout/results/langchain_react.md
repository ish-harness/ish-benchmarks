# langchain_react

Benchmark: independent_tool_fanout

Repetitions: 4

```json
{
  "independent_signal_fanout": {
    "frameworks": [
      {
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 4506.5,
        "mean_wall_ms": 3382.1,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4501.5,
          4512.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4502.0,
          4511.0
        ],
        "wall_ms_iqr": [
          2799.138,
          4442.474
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2804.129,
          4437.484
        ],
        "mean_model_latency_ms": 2807.582,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2597.708,
          3122.687
        ],
        "mean_framework_overhead_ms": 574.518,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          202.337,
          1314.797
        ],
        "mean_tool_span_ms": 158.716,
        "tool_span_iqr": [
          155.78,
          160.644
        ],
        "tool_span_mean_bootstrap_95_ci": [
          156.074,
          160.534
        ],
        "mean_max_tool_concurrency": 3,
        "overlap_rate_pct": 100.0,
        "all_three_overlap_rate_pct": 100.0,
        "controlled_delay_floor_met_pct": 100.0
      },
      {
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 687.5,
        "mean_wall_ms": 3217.66,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          682.5,
          693.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          683.0,
          692.0
        ],
        "wall_ms_iqr": [
          2463.292,
          4321.051
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2506.636,
          4277.707
        ],
        "mean_model_latency_ms": 2716.766,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2460.912,
          2889.024
        ],
        "mean_framework_overhead_ms": 500.894,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          24.332,
          1453.347
        ],
        "mean_tool_span_ms": 474.214,
        "tool_span_iqr": [
          466.811,
          480.886
        ],
        "tool_span_mean_bootstrap_95_ci": [
          467.706,
          480.721
        ],
        "mean_max_tool_concurrency": 1,
        "overlap_rate_pct": 0.0,
        "all_three_overlap_rate_pct": 0.0,
        "controlled_delay_floor_met_pct": 100.0
      },
      {
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 620.8,
        "mean_wall_ms": 3080.53,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          619.25,
          622.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          619.5,
          622.0
        ],
        "wall_ms_iqr": [
          2423.875,
          4251.625
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2449.534,
          4219.007
        ],
        "mean_model_latency_ms": 2913.03,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2283.284,
          4050.322
        ],
        "mean_framework_overhead_ms": 167.5,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          166.25,
          168.75
        ],
        "mean_tool_span_ms": 159.712,
        "tool_span_iqr": [
          158.067,
          160.75
        ],
        "tool_span_mean_bootstrap_95_ci": [
          158.076,
          160.741
        ],
        "mean_max_tool_concurrency": 3,
        "overlap_rate_pct": 100.0,
        "all_three_overlap_rate_pct": 100.0,
        "controlled_delay_floor_met_pct": 100.0
      },
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 1553.5,
        "mean_wall_ms": 2671.823,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1548.25,
          1560.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1548.5,
          1558.75
        ],
        "wall_ms_iqr": [
          2558.942,
          2841.523
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2559.842,
          2814.843
        ],
        "mean_model_latency_ms": 2498.131,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2381.378,
          2647.617
        ],
        "mean_framework_overhead_ms": 173.692,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          166.13,
          186.028
        ],
        "mean_tool_span_ms": 156.861,
        "tool_span_iqr": [
          153.411,
          160.118
        ],
        "tool_span_mean_bootstrap_95_ci": [
          153.618,
          160.104
        ],
        "mean_max_tool_concurrency": 3,
        "overlap_rate_pct": 100.0,
        "all_three_overlap_rate_pct": 100.0,
        "controlled_delay_floor_met_pct": 100.0
      },
      {
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 623.8,
        "mean_wall_ms": 2914.23,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          620.0,
          628.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          620.0,
          627.5
        ],
        "wall_ms_iqr": [
          2445.807,
          3334.797
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2489.248,
          3291.356
        ],
        "mean_model_latency_ms": 2737.854,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2311.182,
          3119.077
        ],
        "mean_framework_overhead_ms": 176.376,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          172.278,
          178.784
        ],
        "mean_tool_span_ms": 157.501,
        "tool_span_iqr": [
          152.981,
          160.32
        ],
        "tool_span_mean_bootstrap_95_ci": [
          153.459,
          160.267
        ],
        "mean_max_tool_concurrency": 3,
        "overlap_rate_pct": 100.0,
        "all_three_overlap_rate_pct": 100.0,
        "controlled_delay_floor_met_pct": 100.0
      }
    ],
    "winner": null,
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. Fan-out span, controlled-delay validation, overlap rate, and peak concurrency are reported as separate execution metrics. A winner must pass all runs and have a non-overlapping bootstrap 95% mean-interval on the primary metric; overlapping intervals mean no clear winner."
  }
}
```
