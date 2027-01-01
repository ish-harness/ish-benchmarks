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
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 11007.5,
        "mean_wall_ms": 6675.776,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          10917.75,
          11141.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          10922.5,
          11126.25
        ],
        "wall_ms_iqr": [
          6294.398,
          6999.88
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6313.72,
          6980.557
        ],
        "mean_model_latency_ms": 6511.039,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6205.584,
          6701.82
        ],
        "mean_framework_overhead_ms": 164.737,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          106.28,
          279.827
        ],
        "source_fact_grounding_rate_pct": 100.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "google_adk",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 7362,
        "mean_wall_ms": 7612.116,
        "mean_model_calls": 3,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          7278.0,
          7479.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          7279.0,
          7455.0
        ],
        "wall_ms_iqr": [
          6848.477,
          8517.736
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          6880.472,
          8343.76
        ],
        "mean_model_latency_ms": 7080.933,
        "model_latency_ms_mean_bootstrap_95_ci": [
          6241.717,
          8171.907
        ],
        "mean_framework_overhead_ms": 531.183,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          49.833,
          1491.47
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
        "mean_total_tokens": 4128.8,
        "mean_wall_ms": 5446.785,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4059.0,
          4195.75
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4070.0,
          4187.5
        ],
        "wall_ms_iqr": [
          5019.037,
          5872.257
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          5054.79,
          5836.503
        ],
        "mean_model_latency_ms": 5423.57,
        "model_latency_ms_mean_bootstrap_95_ci": [
          5031.427,
          5821.452
        ],
        "mean_framework_overhead_ms": 23.214,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          15.052,
          39.088
        ],
        "source_fact_grounding_rate_pct": 100.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "ish_blackboard",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 4977,
        "mean_wall_ms": 5460.545,
        "mean_model_calls": 2,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          4919.5,
          5029.0
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          4929.25,
          5020.0
        ],
        "wall_ms_iqr": [
          5349.559,
          5597.242
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          5354.702,
          5566.387
        ],
        "mean_model_latency_ms": 5443.214,
        "model_latency_ms_mean_bootstrap_95_ci": [
          5337.968,
          5548.459
        ],
        "mean_framework_overhead_ms": 17.331,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          16.733,
          17.928
        ],
        "source_fact_grounding_rate_pct": 100.0,
        "additional_read_rate_pct": 100.0
      },
      {
        "framework": "langchain_react",
        "runs": 4,
        "successful_runs": 4,
        "success_rate_pct": 100.0,
        "mean_correctness_checks": 38,
        "required_correctness_checks": 38,
        "mean_total_tokens": 5762.8,
        "mean_wall_ms": 7715.427,
        "mean_model_calls": 3,
        "success_rate_wilson_95_ci_pct": [
          51.0,
          100.0
        ],
        "total_tokens_iqr": [
          5741.25,
          5789.5
        ],
        "total_tokens_mean_bootstrap_95_ci": [
          5741.5,
          5789.25
        ],
        "wall_ms_iqr": [
          7183.18,
          8623.253
        ],
        "wall_ms_mean_bootstrap_95_ci": [
          7185.878,
          8548.965
        ],
        "mean_model_latency_ms": 7381.502,
        "model_latency_ms_mean_bootstrap_95_ci": [
          7159.91,
          7603.094
        ],
        "mean_framework_overhead_ms": 333.925,
        "framework_overhead_ms_mean_bootstrap_95_ci": [
          25.32,
          949.533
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
