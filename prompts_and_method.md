# Prompts / classification logic used

No external LLM prompt or paid API was used. The 200 messages were classified with a deterministic Python rule-based workflow so the run is reproducible and has no model-token charge.

The workflow uses these exact labels:
payment_failed, refund_request, certificate_not_received, login_issue, course_access, price_question, job_guarantee_question, stop_messages

Decision order:
1. stop_messages: STOP, unsubscribe, remove my number, stop sending messages, mat bhejo message.
2. payment_failed: payment/transaction failed, money or amount debited/deducted, paisa kat gaya, UPI deducted, paid amount still pending.
3. refund_request: refund, return my money, cancel order, bought by mistake, course not useful.
4. certificate_not_received: certificate missing, not received, download link issue, certificate timing/name issue.
5. login_issue: OTP, password reset, user not found, login loop, cannot log in, immediate logout.
6. price_question: price, course cost, discount, student discount, EMI.
7. job_guarantee_question: job/placement/internship guarantee or whether companies will call after certification.
8. course_access: purchased course not found/opening, locked module after payment, video/audio/lesson access issues.

Precedence matters: a debited/failed/pending payment is payment_failed even if the message also says the course did not open. A locked module after a successful payment is course_access. STOP/unsubscribe takes precedence over other wording.

Unmatched-message fallback: course_access. This is a limitation, not a confidence-based prediction; inspect fallback cases before production use.

Reply generation: the 10 selected messages were drafted manually using the provided reply_policy.txt. The exact policy was followed; no reply was generated for the other 190 rows.
