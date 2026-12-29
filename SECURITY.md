# Security Policy

## Scope

This repository is an early-stage research codebase. Security issues involving data handling, dependency vulnerabilities, unsafe deserialization, credential exposure, or unintended data disclosure are in scope.

## Reporting

Please do not publish exploit details or sensitive data in a public issue. Contact the repository maintainer privately through the GitHub profile associated with this repository.

## Data and artifact handling

- Do not commit API keys, access tokens, passwords, or service-account credentials.
- Treat externally sourced text as untrusted input.
- Avoid loading untrusted serialized model artifacts.
- Keep private or restricted datasets outside version control.
