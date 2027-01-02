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
        "successful_runs": 0,
        "success_rate_pct": 0.0,
        "mean_correctness_checks": 9,
        "required_correctness_checks": 38,
        "mean_total_tokens": 20577.5,
        "mean_wall_ms": 6441.698,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          0.0,
          49.0
        ],
        "total_tokens_iqr": [
          20367.0,
          20705.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          20368.0,
          20704.5
        ],
        "wall_ms_iqr": [
          6099.534,
          6742.506
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6169.712,
          6713.685
        ],
        "mean_model_latency_ms": 6347.818,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6051.239,
          6644.396
        ],
        "mean_framework_overhead_ms": 93.88,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          60.537,
          146.469
        ],
        "source_fact_grounding_rate_pct": 0.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 0,
        "success_rate_pct": 0.0,
        "mean_correctness_checks": 9,
        "required_correctness_checks": 38,
        "mean_total_tokens": 12398,
        "mean_wall_ms": 7062.048,
        "mean_model_calls": 3,
        "success_rate_wilson_95_ci_pct": [
          0.0,
          49.0
        ],
        "total_tokens_iqr": [
          12250.75,
          12579.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          12254.5,
          12541.5
        ],
        "wall_ms_iqr": [
          6822.87,
          7410.065
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6843.795,
          7376.283
        ],
        "mean_model_latency_ms": 6819.679,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6701.921,
          6931.442
        ],
        "mean_framework_overhead_ms": 242.369,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          18.12,
          674.361
        ],
        "source_fact_grounding_rate_pct": 0.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "ish",
        "runs": 4,
        "successful_runs": 0,
        "success_rate_pct": 0.0,
        "mean_correctness_checks": 9,
        "required_correctness_checks": 38,
        "mean_total_tokens": 18289.5,
        "mean_wall_ms": 11363.842,
        "mean_model_calls": 3.5,
        "success_rate_wilson_95_ci_pct": [
          0.0,
          49.0
        ],
        "total_tokens_iqr": [
          14646.0,
          21841.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          14952.0,
          21627.0
        ],
        "wall_ms_iqr": [
          9755.528,
          12975.338
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          9825.325,
          12902.359
        ],
        "mean_model_latency_ms": 11328.676,
        "model_latency_ms_mean_bootstrap_95_ci": [
          9803.032,
          12854.322
        ],
        "mean_framework_overhead_ms": 35.166,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          16.154,
          67.049
        ],
        "source_fact_grounding_rate_pct": 0.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 0,
        "success_rate_pct": 0.0,
        "mean_correctness_checks": 9,
        "required_correctness_checks": 38,
        "mean_total_tokens": 21723.2,
        "mean_wall_ms": 11278.561,
        "mean_model_calls": 3.5,
        "success_rate_wilson_95_ci_pct": [
          0.0,
          49.0
        ],
        "total_tokens_iqr": [
          17660.5,
          25724.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          17723.0,
          25723.5
        ],
        "wall_ms_iqr": [
          9144.213,
          13380.884
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          9300.427,
          13256.694
        ],
        "mean_model_latency_ms": 11268.179,
        "model_latency_ms_mean_bootstrap_95_ci": [
          9292.515,
          13243.843
        ],
        "mean_framework_overhead_ms": 10.382,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          7.912,
          14.172
        ],
        "source_fact_grounding_rate_pct": 0.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 0,
        "success_rate_pct": 0.0,
        "mean_correctness_checks": 9,
        "required_correctness_checks": 38,
        "mean_total_tokens": 11066.5,
        "mean_wall_ms": 7061.482,
        "mean_model_calls": 3,
        "success_rate_wilson_95_ci_pct": [
          0.0,
          49.0
        ],
        "total_tokens_iqr": [
          10915.25,
          11220.25
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          10938.25,
          11197.25
        ],
        "wall_ms_iqr": [
          6673.45,
          7733.64
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6688.364,
          7704.059
        ],
        "mean_model_latency_ms": 6703.381,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6638.166,
          6781.055
        ],
        "mean_framework_overhead_ms": 358.102,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          17.349,
          1021.671
        ],
        "source_fact_grounding_rate_pct": 0.0,
        "additional_read_rate_pct": 100.0
      }
    ],
    "winner": null,
    "winner_scope": "all_included_frameworks",
    "winner_rule": "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie. A winner must pass all runs and have a non-overlapping bootstrap 95% mean interval on the primary metric; overlapping intervals mean no clear winner."
  }
}
```
