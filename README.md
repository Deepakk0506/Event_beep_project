# Beep hiring task - Gen AI Tools & Automation

## Files
- `beep_classification_results.csv`: required three columns (`message_id`, `intent`, `draft_reply`) for all 200 messages.
- `beep_results_workbook.xlsx`: Results tab has the required three columns; Intent_Summary and Audit tabs are supporting checks.
- `workflow.py`: rerunnable local classifier.
- `prompts_and_method.md`: exact classification logic/method; no paid LLM prompt was used.
- `cost_analysis.md`: cost calculation and limitations.
- `reply_policy.txt`: supplied task policy.
- `support_messages_200.csv`: supplied input.

## Run
Install dependencies:
    pip install pandas openpyxl

Run from this directory:
    python workflow.py --input support_messages_200.csv --policy reply_policy.txt --output rerun_results.csv

The script expects `message_id` and `message` columns. It writes a CSV with `message_id`, `intent`, and blank `draft_reply` fields. The 10 reviewed example replies in the submitted workbook/CSV were added separately.

## Important limitations
This is a deterministic keyword/rule baseline, not a trained model or LLM classifier. It can miss unfamiliar phrasing and nuanced or multiple-intent messages. The fallback label is `course_access` and must be manually reviewed if reached. No hidden ground-truth labels were provided, so accuracy against Beep's private labels cannot be measured. The policy only specifies the rules in `reply_policy.txt`; it does not provide detailed troubleshooting steps for login or course-access cases.
