# Jira Service Management Design

## Service project
- Name: Bank Employee IT Service Desk
- Key: BANKSD
- Audience: Fictional internal employees
- Portal introduction: “Request IT help, report an issue, or find a self-service answer.”

## Request types
| Request type | Fields | Routing |
|---|---|---|
| Report an IT incident | Affected service, impact, urgency, description | Incident queue |
| Request system access | System, business reason, manager | Access queue; approval |
| Request hardware | Device type, location, justification | Workplace queue |
| Request software | Software, business reason, device | Software queue |
| Report an account issue | Service, error details | Identity queue |
| Request a standard change | Change summary, risk, implementation and rollback | Change review queue |

## Queues
- High Priority Incidents
- Unassigned Requests
- Access Requests Awaiting Approval
- SLA at Risk
- Waiting for Customer
- Changes Awaiting Review

## SLA design (illustrative targets; validate business policy)
| Priority | First response target | Resolution target |
|---|---:|---:|
| Critical | 15 minutes | 4 hours |
| High | 30 minutes | 8 business hours |
| Medium | 4 business hours | 3 business days |
| Low | 1 business day | 5 business days |

These are sample targets for a portfolio exercise, not RBI policy. Define the service calendar and pause conditions explicitly.

## Approval flow
1. Employee submits an access request.
2. Agent validates completeness.
3. Manager receives an approval request.
4. Approved requests move to fulfilment.
5. Rejected requests are returned with a reason.
6. Agent records completion and closes the request.

## Incident handling
1. Capture affected service, impact and urgency.
2. Calculate priority using the agreed matrix.
3. Assign to the correct queue.
4. Escalate critical/high incidents according to policy.
5. Record resolution and user confirmation.
6. Link a problem record for recurring incidents.

## Assets / CMDB optional extension
If Assets is available in the tenant plan, create a small fictional asset register with asset tag, device type, assigned department, lifecycle status and support owner. Do not enter real employee or device data. If unavailable, document the data model and mark it as a proposed extension rather than a configured feature.
