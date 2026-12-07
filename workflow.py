#!/usr/bin/env python3
"""
Beep Gen AI Tools & Automation task - reproducible first-pass classifier.

Run:
    pip install pandas openpyxl
    python workflow.py --input support_messages_200.csv --policy reply_policy.txt --output results.csv

This implementation is deterministic and uses local keyword/rule matching.
It does not call an LLM API. Ambiguous messages should be reviewed by a human.
"""
import argparse
import re
import pandas as pd

INTENTS = {
    "payment_failed", "refund_request", "certificate_not_received", "login_issue",
    "course_access", "price_question", "job_guarantee_question", "stop_messages"
}

def classify(message: str) -> str:
    s = str(message).lower()

    # Opt-out requests take precedence.
    if re.search(r'\bstop\b|unsubscribe|remove my number|mat bhejo message|stop sending messages', s):
        return "stop_messages"

    # Payment/debit/pending issues take precedence over course-access symptoms.
    if (re.search(r'payment failed|transaction failed|amount gone|amount debited|money debited|amount deducted|paisa kat|paid 249|paid.*pending|upi se pay', s)
            or ("payment" in s and "pending" in s)):
        return "payment_failed"

    if re.search(r'refund|return my money|cancel my order|bought by mistake|galti se buy|course not useful', s):
        return "refund_request"
    if re.search(r'certificate|certificat', s):
        return "certificate_not_received"
    if re.search(r'otp|cannot login|can.t login|login loop|forgot password|reset email|user not found|login karte hi logout|login ke liye', s):
        return "login_issue"
    if re.search(r'price|mehenga|discount|emi|249|1499|student discount', s):
        return "price_question"
    if re.search(r'placement|job guarantee|internship|course ke baad job|companies call|job milegi', s):
        return "job_guarantee_question"
    if re.search(r'course khul|course access|purchased course|module .*locked|videos are not loading|audio missing|lesson', s):
        return "course_access"

    # Fallback is explicit and should be checked manually.
    return "course_access"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="support_messages_200.csv")
    parser.add_argument("--policy", default="reply_policy.txt")
    parser.add_argument("--output", default="results.csv")
    args = parser.parse_args()

    # Read policy to keep it alongside the workflow; labels/rules are encoded above.
    with open(args.policy, encoding="utf-8") as f:
        policy_text = f.read()
    data = pd.read_csv(args.input)
    required = {"message_id", "message"}
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Missing required input columns: {sorted(missing)}")

    data["intent"] = data["message"].apply(classify)
    if not set(data["intent"]).issubset(INTENTS):
        raise ValueError("Classifier produced an invalid intent")
    result = data[["message_id", "intent"]].copy()
    result["draft_reply"] = ""
    result.to_csv(args.output, index=False)
    print(f"Classified {len(result)} messages -> {args.output}")
    print(result["intent"].value_counts().to_string())
    print("Note: draft_reply is intentionally blank; add the 10 reviewed policy-based drafts separately.")

if __name__ == "__main__":
    main()
