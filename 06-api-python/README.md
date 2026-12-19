# Jira Cloud REST API Demonstration

This script demonstrates a read-only API call to retrieve a Jira issue. It is intentionally minimal and uses environment variables so credentials are not stored in source code.

## Requirements
- Python 3.9+
- A Jira Cloud test site
- An API token created for your own test account
- Permission to view the test issue

## Setup
Install:
```bash
python -m pip install requests
```

Set environment variables (examples for PowerShell):
```powershell
$env:JIRA_BASE_URL="https://your-site.atlassian.net"
$env:JIRA_EMAIL="your-test-account@example.com"
$env:JIRA_API_TOKEN="paste-your-token-in-your-local-terminal-only"
$env:JIRA_ISSUE_KEY="BANK-1"
```

Run:
```bash
python get_issue.py
```

Do not paste tokens into GitHub, screenshots, chat, or this repository. Revoke any token that is accidentally exposed. Use a test issue with fictional data only.
