# Security policy

Tentabus gives access to people's email. We treat security reports as our highest priority.

## Reporting a vulnerability

**Do not open a public issue or pull request.**

Report privately through GitHub: open the [Security tab](https://github.com/graphicweave/Tentabus/security) of this
repository and choose **Report a vulnerability**, or go straight to the
[private report form](https://github.com/graphicweave/Tentabus/security/advisories/new). Only the maintainers can see
your report. You need a free GitHub account.

Please include the affected version or commit, steps to reproduce, the impact you observed, and whether you want to be credited.

## What to expect

- Acknowledgement within 3 working days.
- An initial assessment and severity within 10 working days.
- A fix or mitigation for critical and high-severity issues as fast as possible, normally within 30 days, released together with an advisory.
- Credit in the advisory if you want it.

We ask reporters to give us reasonable time to release a fix before public disclosure, and not to access mailboxes or data that are not their own while testing.

## Supported versions

Before version 1.0, only the latest release and the `main` branch receive security fixes.

## Scope

In scope: the Tentabus backend, frontend, render host, installer and official Docker images.
Out of scope: the hosting company's own mail servers, DNS, panels and infrastructure, and issues that need a compromised administrator account.
