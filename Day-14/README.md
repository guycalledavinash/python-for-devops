# GitHub-Jira integration examples

The Jira examples demonstrate how a Python script can authenticate to Jira and
list the projects available to the configured account.

Install the required HTTP client:

```bash
python -m pip install requests
```

Set these environment variables before running the project-listing example:

```bash
export JIRA_BASE_URL="https://your-domain.atlassian.net"
export JIRA_EMAIL="your-email@example.com"
export JIRA_API_TOKEN="your-api-token"

python Day-14/examples/list_projects.py
```

Never commit API tokens or other credentials to GitHub. Keep them in your
environment or another approved secret-management system.

