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
        "mean_total_tokens": 9245,
        "mean_wall_ms": 3228.872,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          9232.5,
          9260.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          9233.75,
          9258.75
        ],
        "wall_ms_iqr": [
          2773.191,
          4011.887
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2780.729,
          4004.349
        ],
        "mean_model_latency_ms": 2690.324,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2592.626,
          2760.17
        ],
        "mean_framework_overhead_ms": 538.548,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          183.362,
          1244.338
        ],
        "mean_tool_span_ms": 158.012,
        "tool_span_iqr": [
          153.997,
          160.142
        ],
        "tool_span_mean_bootstrap_95_ci": [
          154.057,
          160.1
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
        "mean_total_tokens": 2042.2,
        "mean_wall_ms": 2926.602,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          2027.25,
          2066.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          2028.25,
          2065.5
        ],
        "wall_ms_iqr": [
          2512.703,
          3562.904
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2512.976,
          3467.565
        ],
        "mean_model_latency_ms": 2649.098,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2506.435,
          2793.793
        ],
        "mean_framework_overhead_ms": 277.504,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          5.483,
          819.981
        ],
        "mean_tool_span_ms": 474.279,
        "tool_span_iqr": [
          464.979,
          482.147
        ],
        "tool_span_mean_bootstrap_95_ci": [
          465.513,
          481.613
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
        "mean_total_tokens": 1914.2,
        "mean_wall_ms": 2316.558,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1909.0,
          1920.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1909.5,
          1920.25
        ],
        "wall_ms_iqr": [
          2209.944,
          2410.142
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2219.148,
          2400.938
        ],
        "mean_model_latency_ms": 2157.93,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2056.722,
          2244.663
        ],
        "mean_framework_overhead_ms": 158.628,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          155.902,
          161.787
        ],
        "mean_tool_span_ms": 155.367,
        "tool_span_iqr": [
          152.566,
          158.902
        ],
        "tool_span_mean_bootstrap_95_ci": [
          152.975,
          158.493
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
        "mean_total_tokens": 4072.2,
        "mean_wall_ms": 2195.885,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4066.0,
          4079.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4067.0,
          4078.0
        ],
        "wall_ms_iqr": [
          2131.034,
          2240.258
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2135.119,
          2236.173
        ],
        "mean_model_latency_ms": 2030.643,
        "model_latency_ms_mean_bootstrap_95_ci": [
          1972.449,
          2072.548
        ],
        "mean_framework_overhead_ms": 165.242,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          160.713,
          170.069
        ],
        "mean_tool_span_ms": 158.615,
        "tool_span_iqr": [
          156.035,
          160.072
        ],
        "tool_span_mean_bootstrap_95_ci": [
          156.186,
          160.061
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
        "mean_total_tokens": 1924.2,
        "mean_wall_ms": 2500.818,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          1916.75,
          1929.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          1917.5,
          1929.0
        ],
        "wall_ms_iqr": [
          2420.972,
          2557.754
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          2435.72,
          2556.244
        ],
        "mean_model_latency_ms": 2335.317,
        "model_latency_ms_mean_bootstrap_95_ci": [
          2265.865,
          2392.15
        ],
        "mean_framework_overhead_ms": 165.5,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          161.659,
          169.342
        ],
        "mean_tool_span_ms": 154.125,
        "tool_span_iqr": [
          151.557,
          158.43
        ],
        "tool_span_mean_bootstrap_95_ci": [
          151.597,
          158.076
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
