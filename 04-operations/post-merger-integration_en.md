[🇫🇷 Lire en Français](post-merger-integration_fr.md) | 🇬🇧 English Version

# Post-Merger Integration (PMI) Playbook

## The Problem
You bought a new company. On Day 1, you have two separate networks, two Active Directories, and two security teams. If you rush the integration, you create massive lateral movement pathways for attackers.

## 1. Day 1: Isolation & Visibility
- **Network Isolation:** Do not connect the acquired company's network directly to the parent company. Use a DMZ or an intermediate firewall.
- **EDR Deployment:** Ensure the parent company's EDR is forcefully installed on all target endpoints immediately.
- **Identity Freeze:** Freeze all privileged access changes in the acquired company until they are audited.

## 2. Day 30: Centralized Logging
- Route the acquired company's logs (firewalls, OS, apps) to the parent company's SIEM.
- Create specific detection rules for the acquired company's environment (they might have different threat vectors).

## 3. Day 90: Identity & Cloud Merge
- **Active Directory Trust:** Establish a one-way trust between the parent and child AD. Do not merge the domains immediately.
- **Cloud Consolidation:** If the acquired company uses AWS, connect their accounts to the parent company's AWS Organization. Apply parent company SCPs (Service Control Policies) to enforce guardrails.

## 4. The "Cultural" Integration
Security is not just technical. 
- Do not fire the acquired CISO on Day 1. They know where the bodies are buried.
- Run a joint tabletop exercise (crisis simulation) within the first 60 days to build trust between the two security teams.
