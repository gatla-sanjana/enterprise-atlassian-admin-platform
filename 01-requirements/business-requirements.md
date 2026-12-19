# Business Requirements — NorthBridge Bank IT Service Management

## 1. Background
NorthBridge Bank is a fictional international bank. Its internal IT team receives requests through email and chat, making ownership, prioritisation and auditability inconsistent. The proposed Atlassian Cloud solution centralises intake, tracking, knowledge and governance.

## 2. Stakeholders
| Stakeholder | Need |
|---|---|
| Employees | Simple portal and visible request status |
| Service desk agents | Categorised queues, priority and assignment |
| IT administrators | Controlled configuration and access |
| Department managers | Approval of selected access and change requests |
| Information security | Least privilege, traceability and periodic review |
| Platform owner | Health, adoption, data quality and improvement reporting |

## 3. Functional requirements
- FR-01: Employees can submit incidents and service requests through a portal.
- FR-02: Agents can triage, assign, prioritise and resolve tickets.
- FR-03: Access requests require manager approval before fulfilment.
- FR-04: High-priority incidents trigger an alert and escalation.
- FR-05: Users can search a Confluence knowledge base for common fixes.
- FR-06: Jira workflows enforce required status transitions.
- FR-07: Project and space access is role-based.
- FR-08: Administrators can review configuration changes and access.
- FR-09: Operational reports show volume, ageing and SLA performance.
- FR-10: A controlled REST API integration can read test issue data.

## 4. Non-functional requirements
- NFR-01: Apply least-privilege access.
- NFR-02: Do not store credentials or sensitive data in issue descriptions.
- NFR-03: Use consistent naming and required fields.
- NFR-04: Keep workflows understandable and documented.
- NFR-05: Test automation in a non-production environment before use.
- NFR-06: Retain evidence of configuration and testing.

## 5. Acceptance criteria
| ID | Acceptance criteria |
|---|---|
| AC-01 | An employee can submit a test request and receive a ticket key. |
| AC-02 | A service desk agent can assign and transition the ticket. |
| AC-03 | A high-priority incident triggers the defined notification. |
| AC-04 | An access request cannot move to fulfilment before approval. |
| AC-05 | A user without the relevant role cannot access restricted admin content. |
| AC-06 | A Confluence support article is linked or surfaced from the service experience. |
| AC-07 | The Python script retrieves a test issue without exposing credentials. |
| AC-08 | A monthly health review can be populated from available reports. |

## 6. Out of scope
Core banking systems, payment processing, customer data, production identity provisioning and real bank security operations.
