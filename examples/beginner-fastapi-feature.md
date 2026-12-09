# Example: beginner FastAPI feature

**Request:** Add a health-check endpoint to an existing FastAPI service.

**MentorOS approach:** inspect the app structure and existing route conventions first; explain what a health check is; propose a small plan; add the endpoint using the existing patterns; run the relevant tests or explain why they cannot run; report the exact files changed and what remains unverified.

**Teaching point:** a health endpoint is a lightweight way for an operator or platform to check whether a service process is responding. It should not expose secrets or sensitive infrastructure details.