# MentorOS in action

This short walkthrough demonstrates the intended interaction. It is an illustrative example, not a recording of a live host test.

## Scenario

You have an existing FastAPI service and want to add a health endpoint. You are still learning backend development.

## Prompt

```text
Use MentorOS. I am new to FastAPI. Please add a GET /health endpoint to this project.
Inspect the existing structure first, explain your plan in simple terms, make the smallest
appropriate change, run the relevant tests, and tell me what I learned.
```

## Expected MentorOS behaviour

1. Inspect the project and follow its existing routing conventions.
2. Explain what a health endpoint does and outline a short plan.
3. Implement the endpoint using the existing project structure.
4. Run the relevant tests if the environment permits.
5. Report changed files, actual test results, limitations, and a concise teaching takeaway.

## What to look for

- Does the agent inspect before editing?
- Does it adapt its explanation to a beginner?
- Does it preserve existing conventions?
- Does it report only tests that were actually run?
- Does it identify what remains unverified?

Use the checks in [acceptance-tests.md](../evaluation/acceptance-tests.md) to evaluate a host integration.
