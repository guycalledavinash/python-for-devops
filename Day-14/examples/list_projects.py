"""List Jira projects using credentials supplied through environment variables."""

import os
import sys

import requests
from requests.auth import HTTPBasicAuth


def main():
    settings = {
        "JIRA_BASE_URL": os.getenv("JIRA_BASE_URL"),
        "JIRA_EMAIL": os.getenv("JIRA_EMAIL"),
        "JIRA_API_TOKEN": os.getenv("JIRA_API_TOKEN"),
    }
    missing = [name for name, value in settings.items() if not value]
    if missing:
        print(f"Error: missing required environment variables: {', '.join(missing)}", file=sys.stderr)
        return 1

    url = f"{settings['JIRA_BASE_URL'].rstrip('/')}/rest/api/3/project"
    try:
        response = requests.get(
            url,
            headers={"Accept": "application/json"},
            auth=HTTPBasicAuth(settings["JIRA_EMAIL"], settings["JIRA_API_TOKEN"]),
            timeout=10,
        )
        response.raise_for_status()
    except requests.Timeout:
        print("Error: Jira request timed out after 10 seconds.", file=sys.stderr)
        return 1
    except requests.RequestException as error:
        print(f"Error: could not retrieve Jira projects: {error}", file=sys.stderr)
        return 1

    try:
        projects = response.json()
    except ValueError:
        print("Error: Jira returned invalid JSON.", file=sys.stderr)
        return 1

    if not projects:
        print("No Jira projects are available.")
        return 0

    for project in projects:
        print(f"{project.get('name', 'Unnamed project')} ({project.get('key', 'no key')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

