# Security policy

## Reporting a vulnerability

Please do not open a public issue for a security problem. Use [Report a vulnerability](https://github.com/maybesayon/tollbooth/security/advisories/new), which is visible only to the maintainers.

Include the version or commit, how you run Tollbooth, and the steps to reproduce. Use test values: never send real provider keys, virtual keys, API tokens, or prompt and response content.

This is a small project maintained in spare time, so there is no guaranteed response time.

## Supported versions

Fixes go into `main` and the next release. Older releases are not patched.

## What is especially worth reporting

- Prompt or response content being stored or logged
- Provider keys, virtual keys, tokens, or webhook URLs being exposed
- Getting past sign-in, roles, or virtual key checks
- Spend going unmetered or getting around a hard budget, other than the overshoot from in-flight requests described in the README
