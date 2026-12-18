"""Three self-written demonstration cases for the checker."""

EXAMPLES = {
    "supported": {
        "reference": "The library opens at 9 AM on weekdays.",
        "answer": "The library opens at 9 AM on weekdays.",
        "expected": ["SUPPORTED"],
        "evidence": [["The library opens at 9 AM on weekdays."]],
    },
    "unsupported": {
        "reference": "The library opens at 9 AM on weekdays.",
        "answer": "The library has a cafe.",
        "expected": ["UNSUPPORTED"],
        "evidence": [[]],
    },
    "mixed": {
        "reference": "The library opens at 9 AM on weekdays. The library is closed on Sunday.",
        "answer": "The library opens at 9 AM on weekdays. The library is open on Sunday. The library has a cafe.",
        "expected": ["SUPPORTED", "CONTRADICTED", "UNSUPPORTED"],
        "evidence": [
            ["The library opens at 9 AM on weekdays."],
            ["The library is closed on Sunday."],
            [],
        ],
    },
}
