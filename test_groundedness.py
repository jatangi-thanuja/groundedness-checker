"""Offline tests using fixed mock Gemini responses."""

import json
import unittest
from types import SimpleNamespace

from examples import EXAMPLES
from groundedness_checker import (
    JudgeOutputError,
    check_groundedness,
    split_sentences,
    validate_judge_response,
)


class MockGemini:
    """Small stand-in for google-genai's client.models interface."""

    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []
        self.models = self

    def generate_content(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(text=next(self.responses))


def response(claim, verdict, evidence, explanation="The reference provides this evidence."):
    return json.dumps({
        "claim": claim,
        "verdict": verdict,
        "evidence": evidence,
        "explanation": explanation,
    })


class GroundednessCheckerTests(unittest.TestCase):
    def test_three_examples_with_mocked_judge(self):
        for name, example in EXAMPLES.items():
            with self.subTest(example=name):
                claims = split_sentences(example["answer"])
                mock = MockGemini([
                    response(claim, verdict, evidence)
                    for claim, verdict, evidence in zip(
                        claims, example["expected"], example["evidence"]
                    )
                ])
                results = check_groundedness(example["reference"], example["answer"], mock)
                self.assertEqual([item["verdict"] for item in results], example["expected"])
                self.assertEqual(len(mock.calls), len(claims))

    def test_supported_result_returns_exact_reference_evidence(self):
        example = EXAMPLES["supported"]
        claim = split_sentences(example["answer"])[0]
        mock = MockGemini([response(claim, "SUPPORTED", example["evidence"][0])])
        result = check_groundedness(example["reference"], example["answer"], mock)[0]
        self.assertEqual(result["evidence"][0], example["evidence"][0][0])
        self.assertIn(result["evidence"][0], example["reference"])

    def test_no_evidence_cannot_be_a_contradiction(self):
        result = validate_judge_response(
            response("Unmentioned claim.", "CONTRADICTED", []),
            "Unmentioned claim.",
            "A reference without that information.",
        )
        self.assertEqual(result["verdict"], "UNSUPPORTED")

    def test_invalid_verdict_claim_and_quote_are_rejected(self):
        with self.assertRaises(JudgeOutputError):
            validate_judge_response(response("Claim.", "MAYBE", []), "Claim.", "Text.")
        with self.assertRaises(JudgeOutputError):
            validate_judge_response(response("Other claim.", "UNSUPPORTED", []), "Claim.", "Text.")
        with self.assertRaises(JudgeOutputError):
            validate_judge_response(response("Claim.", "SUPPORTED", ["not exact"]), "Claim.", "Text.")


if __name__ == "__main__":
    unittest.main()
