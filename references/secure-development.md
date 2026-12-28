# Secure Development Guide

## Secure design

- Define assets, trust boundaries, actors, and abuse cases before implementation.
- Apply least privilege and deny-by-default authorization.
- Enforce authorization on the server for every sensitive action and object.
- Keep security decisions centralized and auditable.
- Minimize sensitive data collection, retention, and exposure.

## Application controls

### Input and output
- Validate input against explicit schemas, types, lengths, and allowed values.
- Use parameterized database queries; do not concatenate untrusted input into queries.
- Encode output for its destination context.
- Treat uploaded files as untrusted; enforce size/type limits and store them outside executable paths.
- Avoid unsafe deserialization and dynamic evaluation of untrusted data.

### Identity and sessions
- Use established authentication libraries and secure password hashing.
- Prefer phishing-resistant MFA where practical.
- Use secure, HttpOnly, and appropriate SameSite cookie settings.
- Rotate session identifiers after authentication or privilege changes.
- Apply rate limits and safe account-recovery controls.

### Secrets and cryptography
- Keep secrets out of source code, logs, client bundles, and tickets.
- Use a managed secret store and least-privilege access.
- Prefer maintained, standard cryptographic libraries and protocols.
- Plan key rotation and revocation; do not invent cryptographic algorithms.

### Browser and API security
- Configure appropriate security headers and a restrictive Content Security Policy.
- Apply CORS narrowly; CORS is not an authorization mechanism.
- Validate API authorization independently of client-side controls.
- Avoid exposing stack traces, internal identifiers, and sensitive error details.

## Dependencies and delivery pipeline

- Pin and review dependencies according to project policy.
- Monitor advisories and remove unsupported components.
- Protect build identities, signing keys, release permissions, and deployment secrets.
- Require review and provenance controls for sensitive pipeline changes.
- Generate and review software bills of materials when appropriate.
- Separate build, test, and production privileges.

## Cloud and infrastructure

- Prefer private-by-default resources and narrowly scoped network rules.
- Use workload identities instead of long-lived static credentials where possible.
- Enable audit logging and protect logs from unauthorized modification.
- Encrypt sensitive data in transit and at rest using supported platform controls.
- Test backup restoration and disaster recovery, not just backup creation.

## Review checklist

- [ ] Authorization enforced server-side for every protected resource
- [ ] Inputs validated and database operations parameterized
- [ ] Secrets absent from code, logs, and artifacts
- [ ] Dependencies supported and reviewed
- [ ] Errors do not expose sensitive internals
- [ ] Security-relevant events logged without recording secrets
- [ ] Least privilege applied to users, services, and pipelines
- [ ] Tests cover access-control and security-critical behavior
- [ ] Deployment and rollback procedures documented

## Verification

Use code review, unit and integration tests, static analysis, dependency scanning, and approved dynamic testing in an isolated or authorized environment. A clean tool report is not proof of absence of vulnerabilities; review scope and false-negative limitations.
