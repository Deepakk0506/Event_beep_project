# Cost calculation

Implementation: local Python + pandas rule-based classification; no external LLM/API, hosted automation platform, or paid database.

- API/model input tokens: 0
- API/model output tokens: 0
- API cost per 1,000 messages: ₹0
- Paid platform cost per 1,000 messages: ₹0
- Total direct software/API cost per 1,000 messages: ₹0

How calculated: the workflow performs local string/regular-expression checks against each message. It makes no billable network calls and uses no paid service. This excludes the user's computer/electricity, internet plan, and human review time, which vary and were not measured. Therefore ₹0 is the direct software/API cost, not the full economic cost of operating a support team.

Trade-off: the approach is inexpensive and reproducible but less robust than an LLM for novel wording, spelling variation, mixed intents, or context-dependent messages. Human review is recommended for uncertain/fallback cases. A production LLM workflow would need model-specific token usage and current pricing to calculate a non-zero estimate.
