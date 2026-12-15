[Lire en Français](ma-cyber-checklist_fr.md) | English Version

# M&A Cyber Due Diligence Checklist

## The Goal
When acquiring a company, you inherit their cyber debt. This checklist is used during the Due Diligence phase to identify hidden liabilities before signing the deal.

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
- **Day 1:** Isolate the target's network from the parent company to prevent lateral movement.
- **Day 30:** Deploy EDR and central logging to the target.
- **Day 90:** Migrate the target's IAM to the parent company's SSO.

