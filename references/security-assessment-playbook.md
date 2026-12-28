# Security Assessment Playbook

## 1. Define scope and authorization

Record the owner, approved assets, environment, permitted methods, testing window, exclusions, points of contact, and stop conditions. Never assume that public reachability implies permission. If scope is unclear, limit work to architecture review and general defensive advice.

## 2. Establish context

Capture:
- Business purpose and criticality
- Data types and sensitivity
- Internet exposure and trust boundaries
- Identity providers and privileged roles
- Hosting, network, and deployment model
- Technology and version inventory
- Existing controls, monitoring, and recovery capabilities

Avoid collecting more sensitive information than necessary.

## 3. Review attack surfaces defensively

Consider:
- Identity lifecycle, MFA, privileged access, and recovery
- Authentication, authorization, and session management
- Input handling, output encoding, and file uploads
- Secrets storage and key management
- Network segmentation and exposed management interfaces
- Cloud storage, service identities, and security groups
- Dependencies, build pipelines, artifacts, and update channels
- Logging, alerting, backups, and recovery testing

Use configuration and code review, vendor documentation, and approved scanners. Keep active tests within written scope and use non-destructive settings.

## 4. Prioritize findings

Assess:
- **Impact:** confidentiality, integrity, availability, safety, legal, and business effects
- **Likelihood:** exposure, prerequisites, exploitability, and threat context
- **Reach:** affected assets, users, and data
- **Controls:** mitigations and detection that are actually in place
- **Confidence:** quality and completeness of evidence

Severity labels should be explained. Do not invent CVSS vectors or imply a formal score when one has not been calculated.

## 5. Report clearly

A useful finding contains:
1. Title and affected component
2. Severity and rationale
3. Evidence with secrets and personal data redacted
4. Business and technical impact
5. Preconditions and confidence
6. Recommended remediation and owner
7. Safe verification approach
8. Residual risk and dependencies

Avoid including weaponizable details that are unnecessary to fix the issue.

## 6. Remediation lifecycle

Prioritize urgent exposed risks, identity weaknesses, known exploited vulnerable components, and high-impact misconfigurations. Assign owners and deadlines, track exceptions with an expiry and compensating controls, verify fixes, and re-assess residual risk.

## 7. Safe verification

Prefer unit tests, configuration assertions, dependency checks, access-control tests in a staging environment, and vendor-supported validation. Back up configurations before changes. Define rollback steps for changes that could affect service availability.
