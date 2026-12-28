[Lire en Français](ma-cyber-checklist_fr.md) | English Version

# M&A Cyber Due Diligence Checklist

> **Illustrative portfolio template:** This checklist is a planning aid for a hypothetical transaction. It is not evidence of a completed due diligence exercise or legal advice. Applicability, scope and findings must be validated for each transaction by the relevant specialists.

## The Goal
An acquisition may introduce inherited cyber risks, control gaps, contractual obligations and remediation costs. This checklist helps structure due diligence to identify and assess potential liabilities before signing the deal.

## 1. Governance & Compliance (Day 1 Risks)
- [ ] Determine whether the target and each relevant entity/service fall within the scope of NIS2, DORA and GDPR; document the legal applicability assessment, competent authorities, registrations, open supervisory matters and remediation commitments.
- [ ] Does the target have a current ISO 27001 certification, or is it self-declared?
- [ ] Are there any class-action lawsuits related to data breaches?

## 2. Architecture & Cloud Integration
- [ ] Are they using AWS, Azure, or on-premise? How complex will the integration be?
- [ ] Do they have a central Identity Provider (Okta, Entra ID), or are they using local AD?
- [ ] What is the technical debt? (e.g., End-of-Life servers, unpatched firewalls).

## 3. Financial Liabilities
- [ ] What is the cost of migrating their infrastructure to our standard?
- [ ] Are there any "poison pill" contracts with third-party vendors (e.g., massive exit fees for cloud providers)?

## 4. Post-Merger Integration (PMI) Plan
- **Pre-close:** Preserve deal confidentiality, restrict diligence access, identify critical services and agree clean-team handling for sensitive data.
- **Day 1:** Maintain network separation by default; permit only explicitly approved, monitored interconnections with documented business justification and rollback.
- **Day 30:** Establish asset and identity inventories, incident escalation, endpoint protection coverage and central security telemetry, prioritising critical assets.
- **Day 90:** Approve a risk-based IAM and network integration plan; migrate only after identity assurance, privileged access, logging, resilience and rollback tests pass.
