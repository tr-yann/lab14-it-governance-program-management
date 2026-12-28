[Lire en Français](post-merger-integration_fr.md) | English Version

# Post-Merger Integration (PMI) Playbook

## The Challenge
After an acquisition, the parent and acquired organisation may have separate networks, identity platforms, security teams and operating practices. Rushed integration can create new trust paths, disrupt business services or expand the attack surface.

## 1. Day 1: Containment, Governance and Visibility
- **Network Separation:** Keep networks separated by default. Permit only documented, monitored and business-approved connections through controlled gateways.
- **Endpoint Security:** Inventory endpoint types, operating systems, critical applications and existing security agents. Validate compatibility, licensing and operational impact before deploying the parent company's EDR. Pilot deployment and define rollback before wider rollout.
- **Privileged Access:** Freeze non-essential privileged-access changes while preserving a controlled emergency-change process with named approvers, logging and time limits.
- **Accountability:** Identify the acquired company's CISO, security leads, critical suppliers and incident contacts. Retain key personnel where their knowledge is material to safe integration.

## 2. First 30 Days: Centralised Logging and Risk Assessment
- Establish secure, approved log forwarding from relevant firewalls, endpoints, identity systems and applications to the parent company's monitoring capability.
- Create detections tailored to the acquired environment and validate time synchronisation, log integrity, retention and access controls.
- Complete an initial risk assessment covering exposed services, vulnerabilities, privileged access, third-party dependencies and ongoing incidents.

## 3. First 90 Days: Identity and Cloud Integration
- **Active Directory:** Do not create a trust relationship by default. Assess forest health, identity assurance, privilege paths, legacy dependencies and compromise indicators first. If a temporary trust is necessary, scope it narrowly, document ownership and monitoring, and define an expiry or removal plan.
- **Cloud Consolidation:** Inventory accounts, workloads, data locations and existing controls before onboarding them to the parent organisation. Test SCPs and guardrails in a non-production or limited scope, document exceptions and provide rollback before broad enforcement.
- **Operating Model:** Agree service ownership, escalation, incident response, vulnerability remediation and assurance reporting across both organisations.

## 4. Cultural and Organisational Integration
Security integration depends on people and operational knowledge as well as technology.
- Establish clear roles and decision rights for the acquired CISO and security team; use retention and transition arrangements where appropriate.
- Run a joint tabletop exercise within the first 60 days to test escalation, communications and recovery responsibilities.
- Track integration risks, decisions, dependencies and unresolved exceptions through the programme governance process.
