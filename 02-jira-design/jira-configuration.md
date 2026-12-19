# Jira Administration Design

## Project
- Project name: Bank IT Operations
- Project key: BANK
- Project type: Company-managed (where available)
- Purpose: Internal tracking of incidents, problems, changes and service work.

## Issue types
| Issue type | Use | Required fields |
|---|---|---|
| Incident | Unplanned interruption | Impact, urgency, affected service |
| Service Request | Standard employee request | Request category, department |
| Problem | Root-cause investigation | Related incidents, root cause |
| Change | Controlled change proposal | Risk, implementation plan, rollback plan |
| Task | Internal work item | Owner, due date, acceptance notes |

## Workflow design
`Open → Triage → In Progress → Waiting for Approval / Waiting for User → Resolved → Closed`

Rules:
- Only authorised agents can move items from Triage to In Progress.
- Access requests require approval before fulfilment.
- Resolution code and resolution notes are required before Resolved.
- Reopened items return to In Progress with a reason.
- Change items require risk and rollback information before approval.

## Fields
- Department (single-select)
- Request Category (single-select)
- Business Impact (Low / Medium / High)
- Urgency (Low / Medium / High)
- Risk Level (Low / Medium / High)
- Resolution Code (single-select)
- Approval Reference (text; no confidential details)

Avoid collecting passwords, authentication codes, payment information or unnecessary personal data.

## Roles and access model
| Role | Intended access |
|---|---|
| Project Administrator | Project configuration; tightly limited membership |
| Service Desk Agent | Work on service tickets |
| Approver | Review assigned approvals only |
| Employee / Reporter | Create and view own requests |
| Auditor / Read-only | Read approved project records and reports |

Use groups rather than assigning permissions to individual users wherever practical. Review actual permission scheme and project-role settings in the tenant; this document is a design, not a live configuration export.

## Naming standards
- Project key: short, stable and meaningful.
- Components: `Workplace`, `Identity-Access`, `Business-Apps`, `Network`.
- Automation rules: `[BANK] - [Trigger] - [Action]`.
- Confluence pages: `[Process] - [Audience] - [Version/Review Date]`.

## Configuration validation
Test with one user from each role. Verify both allowed and denied access. Record the expected result, actual result, date and evidence.
