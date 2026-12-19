# Enterprise IT Service Management & Atlassian Administration Portfolio

**Portfolio type:** Demonstration / simulated banking IT environment  
**Status:** Design and implementation pack. Do not describe the platform as deployed until you have configured it in your own Atlassian Cloud site and captured genuine evidence.

## Business scenario
A fictional international bank, NorthBridge Bank, wants one controlled service-management environment for employee IT requests, incidents, changes, knowledge articles and administrative governance.

## Objectives
- Design Jira projects, issue types, workflows, roles and permissions.
- Design a Jira Service Management (JSM) employee service portal, request types, queues, SLAs and approvals.
- Design a Confluence knowledge hub with controlled access and support articles.
- Specify automation rules and operational notifications.
- Define governance, data-quality, security and Marketplace-app evaluation controls.
- Demonstrate a Python integration pattern using Jira Cloud REST API.

## Scope and assumptions
- All people, tickets, departments and bank details in this repository are fictional.
- Configuration names and sample values are proposed designs, not proof of live configuration.
- Atlassian features and plan availability can vary. Verify feature availability in your own tenant before claiming implementation.
- Never commit API tokens, passwords, customer data or real employee details.

## Repository guide
| Folder | Purpose |
|---|---|
| `01-requirements/` | Business needs, stakeholders and acceptance criteria |
| `02-jira-design/` | Projects, issue types, workflows and permissions |
| `03-jsm-design/` | Portal, request types, queues, SLAs and approvals |
| `04-confluence-design/` | Space structure and knowledge articles |
| `05-automation/` | Automation rule specifications and test cases |
| `06-api-python/` | Safe REST API example and setup |
| `07-governance/` | Security, data quality, Marketplace and audit controls |
| `08-operations/` | Health review, KPIs and improvement backlog |
| `09-evidence/` | Checklist for genuine screenshots and implementation proof |

## Recommended implementation order
1. Create a Jira Cloud site and a company-managed Jira project named `BANK-IT`.
2. Create the JSM service project `BANK-SERVICE` if your plan supports it.
3. Configure roles, permission boundaries, issue types and workflows.
4. Build request types, queues, SLAs and approval steps.
5. Create a Confluence space called `BANK-IT Knowledge Hub`.
6. Add and test automation rules.
7. Run the Python API example against a test issue.
8. Capture screenshots of your own working configuration and update the evidence checklist.

## CV wording
Before implementation, use:  
“Designed an Atlassian Cloud IT service-management portfolio solution covering Jira administration, JSM service workflows, Confluence knowledge management, governance and REST API integration.”

After you implement and test it, you may say which components you personally configured and tested. Do not claim production banking experience or enterprise deployment.
