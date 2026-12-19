import os
import sys
import requests
from requests.auth import HTTPBasicAuth

def main():
    base_url = os.getenv("JIRA_BASE_URL", "").rstrip("/")
    email = os.getenv("JIRA_EMAIL", "")
    token = os.getenv("JIRA_API_TOKEN", "")
    issue_key = os.getenv("JIRA_ISSUE_KEY", "BANK-1")

    missing = [
        name for name, value in {
            "JIRA_BASE_URL": base_url,
            "JIRA_EMAIL": email,
            "JIRA_API_TOKEN": token,
        }.items() if not value
    ]
    if missing:
        print("Missing environment variables: " + ", ".join(missing))
        sys.exit(1)

    url = f"{base_url}/rest/api/3/issue/{issue_key}"
    response = requests.get(
        url,
        auth=HTTPBasicAuth(email, token),
        headers={"Accept": "application/json"},
        params={"fields": "summary,status,issuetype,priority,assignee"},
        timeout=20,
    )

    if response.status_code == 401:
        print("Authentication failed. Check the account email and API token.")
        sys.exit(1)
    if response.status_code == 403:
        print("Access denied. Confirm the account can browse this issue.")
        sys.exit(1)
    if response.status_code == 404:
        print("Issue not found. Check the issue key and site URL.")
        sys.exit(1)

    response.raise_for_status()
    issue = response.json()
    fields = issue.get("fields", {})
    assignee = fields.get("assignee") or {}

    print("Issue:", issue.get("key", issue_key))
    print("Summary:", fields.get("summary", ""))
    print("Type:", (fields.get("issuetype") or {}).get("name", ""))
    print("Status:", (fields.get("status") or {}).get("name", ""))
    print("Priority:", (fields.get("priority") or {}).get("name", ""))
    print("Assignee:", assignee.get("displayName", "Unassigned"))

if __name__ == "__main__":
    main()
