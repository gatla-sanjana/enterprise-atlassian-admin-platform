# Automation Rule Specifications

Create and test these rules in a sandbox or test project. Exact trigger/action labels can vary by Jira plan and interface.

## Rule A — High-priority incident alert
- Trigger: Issue created or priority changed.
- Condition: Issue type = Incident AND priority = Highest.
- Action: Notify the designated incident-response group.
- Guardrail: Do not send repeated alerts for unchanged tickets; use a label or alert flag if supported.
- Test: Create a Highest-priority incident and confirm one alert.

## Rule B — Manager approval for access request
- Trigger: Access request submitted / issue enters approval stage.
- Condition: Request type = Request system access.
- Action: Send approval to the nominated manager.
- Branch: Approved → move to fulfilment; declined → return to requester with reason.
- Test: Verify both approval and rejection paths.

## Rule C — SLA risk escalation
- Trigger: SLA threshold approaching (if supported by the plan).
- Condition: Request is not resolved and is in an active status.
- Action: Notify assignee or team lead and add an escalation label.
- Test: Use a short test SLA in a sandbox to validate behaviour.

## Rule D — Resolution notification
- Trigger: Issue transitioned to Resolved.
- Action: Notify reporter with resolution summary and feedback link if configured.
- Test: Resolve a test issue and confirm the notification.

## Rule E — Unassigned ticket reminder
- Trigger: Scheduled rule, for example every business hour.
- Condition: Status is active AND assignee is empty.
- Action: Notify the service desk queue owner.
- Test: Create an unassigned ticket and verify the reminder.

## Automation governance
- Use clear names: `[BANK] - High Priority Incident - Notify Response Team`.
- Set a rule owner and document purpose.
- Limit rule scope to the relevant project.
- Avoid loops by checking status/labels before updates.
- Review audit logs after tests.
- Document failure handling and notification recipients.
