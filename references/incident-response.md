# Incident Response Guide

## Preparation

Maintain an incident plan with:
- Named incident commander and escalation contacts
- Asset and service inventory
- Logging sources, retention, and access procedures
- Backup and restoration procedures
- Legal, privacy, communications, and regulatory contacts
- Approved containment options and business-impact owners
- Evidence handling and documentation practices

Exercise the plan with tabletop scenarios.

## Triage

Establish:
- What was reported and when
- Which assets, accounts, and data may be affected
- Whether suspicious activity is ongoing
- What evidence supports the report
- Business criticality and safety implications
- Who is authorized to make containment decisions

Separate confirmed facts from indicators and assumptions. Preserve timestamps and original evidence where possible.

## Containment

Choose proportionate, authorized actions. Examples may include isolating an affected endpoint through approved tooling, disabling a compromised account, revoking exposed sessions, or restricting a vulnerable service. Consider operational impact and preserve evidence before making changes where feasible.

Do not delete logs, wipe devices, or rebuild systems before evidence and recovery requirements have been considered. Record who approved each action and when it occurred.

## Eradication and recovery

- Identify and address the root cause.
- Remove unauthorized access and persistence using approved incident procedures.
- Patch or correct the underlying weakness.
- Rotate credentials and keys that may have been exposed, using a trusted process.
- Restore from known-good sources and verify integrity.
- Increase monitoring and validate critical business functions.
- Reconnect systems in a controlled, documented manner.

## Communications and privacy

Share information on a need-to-know basis. Avoid sending secrets or unnecessary personal data in chat, tickets, or reports. Follow organizational legal, privacy, contractual, and regulatory notification procedures; do not guess at reporting deadlines.

## Post-incident review

Document the timeline, impact, root cause, controls that worked or failed, recovery actions, and lessons learned. Create tracked improvements with owners and deadlines. Focus on system improvements rather than blame.

## First-response checklist

- [ ] Activate the approved incident process and notify the right responders
- [ ] Record report time, reporter, affected assets, and initial indicators
- [ ] Preserve relevant logs and evidence
- [ ] Assess ongoing risk and business impact
- [ ] Approve and document proportionate containment
- [ ] Address root cause before restoring normal operations
- [ ] Verify recovery and monitor for recurrence
- [ ] Complete communications and post-incident actions
