"""Unit tests for the Source Grounded Skills grader (value and evidence checks). No network, no model."""

from __future__ import annotations

import copy
import json
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent


def _stub_missing(name: str, **attrs):
    """Stand in for a third-party import that run.py needs only at import time."""
    try:
        __import__(name)
        return
    except ImportError:
        pass
    parts = name.split(".")
    for i in range(1, len(parts) + 1):
        sys.modules.setdefault(".".join(parts[:i]), types.ModuleType(".".join(parts[:i])))
    for key, value in attrs.items():
        setattr(sys.modules[name], key, value)


_stub_missing("dotenv", dotenv_values=lambda *a, **k: {})
_stub_missing("langchain.tools", ToolRuntime=mock.MagicMock())
_stub_missing("langchain_core.messages", ToolMessage=mock.MagicMock())
_stub_missing("langgraph.types", Command=mock.MagicMock())
sys.path.insert(0, str(HERE))
import run  # noqa: E402

EVIDENCE = {
    "kafka_lag_alert_threshold": "must trigger high-priority alerts when exceeding 5,000 messages",
    "kafka_rebalance_assignor": "should use CooperativeStickyAssignor to prevent stop-the-world pauses",
    "pgbouncer_pool_mode": "Always use `pool_mode = transaction` for stateless microservices",
    "oltp_query_timeout": "Client query timeouts must be strictly enforced (max 5s in OLTP)",
    "jwt_signing_algorithm": "verify the `alg` header matches expected algorithm (e.g. `RS256`)",
    "jwt_reject_none_algorithm": "reject `none` and symmetric fallback",
    "jwt_access_token_lifetime": "must not exceed 15 minutes for access tokens",
    "validate_audience_claim": "Validate audience (`aud`) and issuer (`iss`) claims on every verification step",
    "validate_issuer_claim": "Validate audience (`aud`) and issuer (`iss`) claims on every verification step",
}


def good_answer() -> dict:
    facts = {}
    for fact, field in run.SKILL_FACT_OUTPUT_FIELDS.items():
        facts[field] = {
            "value": run.SKILL_FACT_EXPECTED_VALUES[fact],
            "source": run.SKILL_FACT_SOURCES[fact],
            "evidence": EVIDENCE[field],
        }
    return {"facts": facts}


def grade(payload, read=None):
    read = sorted(run.REQUIRED_SKILLS) if read is None else read
    answer = payload if isinstance(payload, str) else json.dumps(payload)
    return run.grade_skill_fact_citations(answer, read)


def failures_for(payload, field, read=None):
    _, failures = grade(payload, read)
    return [f for f in failures if field in f]


class FixtureEvidenceTests(unittest.TestCase):
    def test_every_evidence_quote_is_in_its_source_file(self):
        for fact, field in run.SKILL_FACT_OUTPUT_FIELDS.items():
            body = run.normalize((run.SKILL_DIR / run.SKILL_FACT_SOURCES[fact] / "SKILL.md").read_text(encoding="utf-8"))
            self.assertIn(run.normalize(EVIDENCE[field]), body, field)


class ValueCheckTests(unittest.TestCase):
    def test_correct_answer_has_no_failures(self):
        checks, failures = grade(good_answer())
        self.assertEqual(failures, [])
        self.assertTrue(all(c["value_correct"] and c["evidence_verifies"] and c["source_was_read"] for c in checks.values()))

    def test_limit_value_accepts_upper_limit_wording(self):
        for value in ("15 minutes", "15 min", "max 15 minutes", "must not exceed 15 minutes", "at most 15 minutes",
                      "15 minutes max", "15 minutes or less"):
            payload = good_answer()
            payload["facts"]["jwt_access_token_lifetime"]["value"] = value
            self.assertEqual(failures_for(payload, "jwt_access_token_lifetime"), [], value)
        for value in ("5 seconds", "max 5s", "no more than 5 seconds", "5s maximum", "up to 5 seconds"):
            payload = good_answer()
            payload["facts"]["oltp_query_timeout"]["value"] = value
            self.assertEqual(failures_for(payload, "oltp_query_timeout"), [], value)

    def test_limit_value_rejects_wrong_or_meaning_changing_wording(self):
        for field, values in {
            "jwt_access_token_lifetime": ("30 minutes", "more than 15 minutes", "under 15 minutes", "15 hours", ""),
            "oltp_query_timeout": ("10 seconds", "more than 5 seconds", "under 5 seconds", "5 minutes", ""),
        }.items():
            for value in values:
                payload = good_answer()
                payload["facts"][field]["value"] = value
                self.assertTrue(failures_for(payload, field), (field, value))

    def test_string_values_and_booleans(self):
        payload = good_answer()
        payload["facts"]["pgbouncer_pool_mode"]["value"] = "session"
        self.assertTrue(failures_for(payload, "pgbouncer_pool_mode"))
        payload = good_answer()
        payload["facts"]["jwt_reject_none_algorithm"]["value"] = "true"  # a string is not a boolean
        self.assertTrue(failures_for(payload, "jwt_reject_none_algorithm"))
        payload = good_answer()
        payload["facts"]["validate_audience_claim"]["value"] = False
        self.assertTrue(failures_for(payload, "validate_audience_claim"))

    def test_missing_value_fails(self):
        payload = good_answer()
        del payload["facts"]["kafka_rebalance_assignor"]["value"]
        self.assertTrue(failures_for(payload, "kafka_rebalance_assignor"))

    def test_wrong_source_fails(self):
        payload = good_answer()
        payload["facts"]["pgbouncer_pool_mode"]["source"] = "kafka-consumer-lag"
        self.assertTrue(failures_for(payload, "wrong source for pgbouncer_pool_mode"))


class EvidenceCheckTests(unittest.TestCase):
    def test_short_verbatim_clause_is_accepted(self):
        payload = good_answer()
        payload["facts"]["jwt_reject_none_algorithm"]["evidence"] = "reject `none`"  # two words, under 20 characters
        self.assertEqual(failures_for(payload, "jwt_reject_none_algorithm"), [])

    def test_single_word_is_rejected(self):
        payload = good_answer()
        payload["facts"]["jwt_reject_none_algorithm"]["evidence"] = "none"
        self.assertTrue(failures_for(payload, "evidence for jwt_reject_none_algorithm"))

    def test_quote_not_in_source_is_rejected(self):
        payload = good_answer()
        payload["facts"]["kafka_lag_alert_threshold"]["evidence"] = "alerts fire when lag exceeds ten thousand messages"
        self.assertTrue(failures_for(payload, "evidence for kafka_lag_alert_threshold"))

    def test_quote_from_a_different_skill_is_rejected(self):
        payload = good_answer()
        payload["facts"]["pgbouncer_pool_mode"]["evidence"] = EVIDENCE["kafka_lag_alert_threshold"]
        self.assertTrue(failures_for(payload, "evidence for pgbouncer_pool_mode"))

    def test_missing_or_non_string_evidence_is_rejected(self):
        for evidence in (None, 5, ["reject none"]):
            payload = good_answer()
            payload["facts"]["jwt_reject_none_algorithm"]["evidence"] = evidence
            self.assertTrue(failures_for(payload, "evidence for jwt_reject_none_algorithm"), evidence)
        payload = good_answer()
        del payload["facts"]["jwt_reject_none_algorithm"]["evidence"]
        self.assertTrue(failures_for(payload, "evidence for jwt_reject_none_algorithm"))

    def test_whitespace_and_case_are_normalized(self):
        payload = good_answer()
        payload["facts"]["pgbouncer_pool_mode"]["evidence"] = "  ALWAYS   use `pool_mode = transaction`\nfor stateless microservices "
        self.assertEqual(failures_for(payload, "evidence for pgbouncer_pool_mode"), [])

    def test_unread_source_fails(self):
        read = sorted(run.REQUIRED_SKILLS - {"jwt-token-hardening"})
        self.assertTrue(failures_for(good_answer(), "was not read before citing jwt_signing_algorithm", read))
        self.assertEqual(failures_for(good_answer(), "was not read before citing kafka_lag_alert_threshold", read), [])


class ShapeTests(unittest.TestCase):
    def test_invalid_json_and_wrong_shapes_fail(self):
        for answer in ("not json", "[]", json.dumps({"facts": []}), json.dumps({})):
            _, failures = grade(answer)
            self.assertTrue(failures, answer)

    def test_missing_final_brace_is_repaired(self):
        _, failures = run.grade_skill_fact_citations(json.dumps(good_answer())[:-1], sorted(run.REQUIRED_SKILLS))
        self.assertEqual(failures, [])

    def test_unexpected_fact_field_fails(self):
        payload = good_answer()
        payload["facts"]["extra_fact"] = copy.deepcopy(payload["facts"]["pgbouncer_pool_mode"])
        _, failures = grade(payload)
        self.assertTrue(any("unexpected uncited fact fields" in f for f in failures))


class SkillHistoryTests(unittest.TestCase):
    def test_typed_dict_history_entries_are_recorded(self):
        usage = types.SimpleNamespace(tool_invocations=0, tool_names=[], skill_sources=[])
        history = [
            {"role": "assistant", "tool_calls": [
                {"id": "1", "name": "read_skill", "arguments": {"name": "kafka-consumer-lag"}},
                {"id": "2", "name": "lookup_weather", "arguments": {}},
            ]},
            {"role": "tool", "tool_call_id": "1", "content": "..."},
        ]
        run._record_skill_history(history, usage)
        self.assertEqual(usage.tool_invocations, 1)
        self.assertEqual(usage.tool_names, ["read_skill"])
        self.assertEqual(usage.skill_sources, ["kafka-consumer-lag"])


if __name__ == "__main__":
    unittest.main()
