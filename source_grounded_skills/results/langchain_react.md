# langchain_react

Benchmark: source_grounded_skills

Repetitions: 4

```json
{
  "progressive_skills": {
    "frameworks": [
      {
        "framework": "deepagents",
        "runs": 4,
        "successful_runs": 3,
        "success_rate_pct": 75.0,
        "mean_correctness_checks": 37.5,
        "required_correctness_checks": 38,
        "mean_total_tokens": 11052.2,
        "mean_wall_ms": 7236.72,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          30.1,
          95.4
        ],
        "total_tokens_iqr": [
          10909.5,
          11262.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          10912.0,
          11228.25
        ],
        "wall_ms_iqr": [
          6512.999,
          7862.254
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6649.122,
          7777.22
        ],
        "mean_model_latency_ms": 7103.358,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6524.05,
          7624.749
        ],
        "mean_framework_overhead_ms": 133.362,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          98.049,
          178.324
        ],
        "source_fact_grounding_rate_pct": 75.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 7334.8,
        "mean_wall_ms": 7839.244,
        "mean_model_calls": 3,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          7214.5,
          7453.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          7235.5,
          7432.75
        ],
        "wall_ms_iqr": [
          6485.87,
          9227.896
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6736.416,
          8944.666
        ],
        "mean_model_latency_ms": 7691.231,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6704.494,
          8677.968
        ],
        "mean_framework_overhead_ms": 148.013,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          30.227,
          378.178
        ],
        "source_fact_grounding_rate_pct": 100.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "ish",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 4171.5,
        "mean_wall_ms": 5715.305,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4080.25,
          4256.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4080.5,
          4256.5
        ],
        "wall_ms_iqr": [
          4902.515,
          6377.745
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          5077.944,
          6324.001
        ],
        "mean_model_latency_ms": 5635.797,
        "model_latency_ms_mean_bootstrap_95_ci": [
          5052.36,
          6179.679
        ],
        "mean_framework_overhead_ms": 79.507,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          14.693,
          207.074
        ],
        "source_fact_grounding_rate_pct": 100.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 3,
        "success_rate_pct": 75.0,
        "mean_correctness_checks": 37.8,
        "required_correctness_checks": 38,
        "mean_total_tokens": 4984.5,
        "mean_wall_ms": 5733.791,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          30.1,
          95.4
        ],
        "total_tokens_iqr": [
          4895.75,
          5057.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4911.5,
          5057.5
        ],
        "wall_ms_iqr": [
          5127.584,
          6287.236
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          5241.985,
          6196.61
        ],
        "mean_model_latency_ms": 5715.964,
        "model_latency_ms_mean_bootstrap_95_ci": [
          5222.485,
          6179.382
        ],
        "mean_framework_overhead_ms": 17.827,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          15.419,
          19.768
        ],
        "source_fact_grounding_rate_pct": 75.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 5812.2,
        "mean_wall_ms": 8376.19,
        "mean_model_calls": 3,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          5709.75,
          5939.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          5717.5,
          5911.5
        ],
        "wall_ms_iqr": [
          7479.028,
          9466.014
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          7605.372,
          9339.669
        ],
        "mean_model_latency_ms": 8219.419,
        "model_latency_ms_mean_bootstrap_95_ci": [
          7576.171,
          8929.932
        ],
        "mean_framework_overhead_ms": 156.77,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          25.678,
          410.074
        ],
        "source_fact_grounding_rate_pct": 100.0,
        "additional_read_rate_pct": 100.0
      }
    ],
    "winner": "ish",
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. A winner must pass all runs and have a non-overlapping bootstrap 95% mean interval on the primary metric; overlapping intervals mean no clear winner."
  }
}
```
