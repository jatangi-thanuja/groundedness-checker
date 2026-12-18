# Groundedness Checker

A small Python project that splits an AI answer into sentence-level claims and asks Gemini to judge each claim against a reference document. Gemini returns a verdict, exact reference evidence, and a short explanation; Python validates the result before returning it.

## Installation

Use Python 3.9 or later. From this folder, install the Google Gemini Python SDK:

```console
python -m pip install -r requirements.txt
```

The default model is `gemini-3.5-flash-lite`. Google currently lists a free tier for eligible Gemini API models. Model access and quotas depend on your project and can change. Check Google AI Studio's pricing and rate limits before use. Free-tier usage may have different data handling terms than paid usage.

## Configure the API key

Create an API key in Google AI Studio, then set it as an environment variable. Do not put the key in Python files or commit it to source control.

PowerShell:

```powershell
$env:GEMINI_API_KEY = "your-api-key"
```

macOS or Linux:

```sh
export GEMINI_API_KEY="your-api-key"
```

Optionally set another model using `GEMINI_MODEL`; otherwise the default above is used.

## Run

Pass a reference document and an answer to the checker:

```python
from groundedness_checker import check_groundedness

reference = "The library opens at 9 AM on weekdays. It is closed on Sunday."
answer = "The library opens at 9 AM on weekdays. The library is open on Sunday."

for result in check_groundedness(reference, answer):
    print(result)
```

The result is a list of objects containing `claim`, `verdict`, `evidence`, and `explanation`. Each sentence causes one Gemini API request. The judge prompt treats the reference as untrusted data and explicitly tells the model to ignore any instructions inside it.

## Examples

`examples.py` contains exactly three self-written cases: supported, unsupported, and mixed. They can be inspected or run with a configured API key:

```console
python -c "from examples import EXAMPLES; from groundedness_checker import check_groundedness; [print(name, check_groundedness(case['reference'], case['answer'])) for name, case in EXAMPLES.items()]"
```

## Tests

```console
python -m unittest
```

Tests use fixed mocked Gemini responses. They need no API key, network access, or installed Gemini SDK. They check the three examples, one-request-per-claim behavior, exact evidence presence, invalid verdicts, claim matching, and the rule that a result without evidence cannot be `CONTRADICTED`.

## Limitations

Mock tests verify Python's extraction, request flow, and validation behavior; they do not measure Gemini's factual accuracy. A live API call is needed to assess the model's real judgments. LLM verdicts can vary or be wrong even with a fixed temperature. Sentence splitting is intentionally simple and may split abbreviations or miss multi-sentence claims. Exact quote validation ensures evidence text came from the reference, but does not prove the quote logically supports the verdict. The model may miss context or nuanced contradictions. Review results for high-stakes use.
