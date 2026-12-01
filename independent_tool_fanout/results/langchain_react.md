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
        "mean_total_tokens": 4510.2,
        "mean_wall_ms": 2945.456,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4508.5,
          4512.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4508.5,
          4512.25
        ],
        "wall_ms_iqr": [
          2560.05,
          3535.41
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2575.108,
          3467.568
        ],
        "mean_model_latency_ms": 2615.773,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2375.955,
          2874.666
        ],
        "mean_framework_overhead_ms": 329.683,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          196.673,
          591.661
        ],
        "mean_tool_span_ms": 158.662,
        "tool_span_iqr": [
          154.967,
          160.785
        ],
        "tool_span_mean_bootstrap_95_ci": [
          155.221,
          160.771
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
        "mean_total_tokens": 692.5,
        "mean_wall_ms": 3039.311,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          689.5,
          694.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          689.5,
          694.0
        ],
        "wall_ms_iqr": [
          2764.363,
          3251.395
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2780.753,
          3235.004
        ],
        "mean_model_latency_ms": 2898.368,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2717.106,
          3079.63
        ],
        "mean_framework_overhead_ms": 140.943,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          17.052,
          383.231
        ],
        "mean_tool_span_ms": 471.488,
        "tool_span_iqr": [
          466.391,
          477.545
        ],
        "tool_span_mean_bootstrap_95_ci": [
          466.516,
          476.461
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
        "mean_total_tokens": 628,
        "mean_wall_ms": 3265.34,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          626.5,
          629.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          626.5,
          629.5
        ],
        "wall_ms_iqr": [
          2544.313,
          4407.327
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2561.851,
          4389.789
        ],
        "mean_model_latency_ms": 3102.133,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2399.841,
          4225.44
        ],
        "mean_framework_overhead_ms": 163.207,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          162.225,
          164.135
        ],
        "mean_tool_span_ms": 158.562,
        "tool_span_iqr": [
          157.072,
          159.773
        ],
        "tool_span_mean_bootstrap_95_ci": [
          157.138,
          159.707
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
        "mean_total_tokens": 1480,
        "mean_wall_ms": 3243.289,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1471.75,
          1489.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1472.5,
          1487.5
        ],
        "wall_ms_iqr": [
          2978.151,
          3596.227
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2995.178,
          3533.101
        ],
        "mean_model_latency_ms": 2703.307,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2516.822,
          2889.792
        ],
        "mean_framework_overhead_ms": 539.983,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          478.358,
          653.316
        ],
        "mean_tool_span_ms": 475.176,
        "tool_span_iqr": [
          471.051,
          481.452
        ],
        "tool_span_mean_bootstrap_95_ci": [
          471.285,
          481.219
        ],
        "mean_max_tool_concurrency": 1,
        "overlap_rate_pct": 0.0,
        "all_three_overlap_rate_pct": 0.0,
        "controlled_delay_floor_met_pct": 100.0
      },
      {
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_total_tokens": 623.2,
        "mean_wall_ms": 2874.05,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          620.25,
          625.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          620.5,
          625.0
        ],
        "wall_ms_iqr": [
          2435.039,
          3448.207
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2477.678,
          3360.234
        ],
        "mean_model_latency_ms": 2695.2,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2297.448,
          3180.988
        ],
        "mean_framework_overhead_ms": 178.849,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          176.787,
          182.292
        ],
        "mean_tool_span_ms": 159.036,
        "tool_span_iqr": [
          157.047,
          160.369
        ],
        "tool_span_mean_bootstrap_95_ci": [
          157.15,
          160.266
        ],
        "mean_max_tool_concurrency": 3,
        "overlap_rate_pct": 100.0,
        "all_three_overlap_rate_pct": 100.0,
        "controlled_delay_floor_met_pct": 100.0
      }
    ],
    "winner": "langchain_react",
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. Fan-out span, controlled-delay validation, overlap rate, and peak concurrency are reported as separate execution metrics. A winner must pass all runs and have a non-overlapping bootstrap 95% mean-interval on the primary metric; overlapping intervals mean no clear winner."
  }
}
```
