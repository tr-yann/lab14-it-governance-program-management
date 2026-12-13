[🇬🇧 Read in English](ma-cyber-checklist_en.md) | 🇫🇷 Version Française

# Checklist de Due Diligence Cyber (M&A)

## L'Objectif
Lors de l'acquisition d'une entreprise, vous héritez de sa dette cyber. Cette checklist est utilisée pendant la phase de Due Diligence pour identifier les passifs cachés avant de signer l'accord.

## 1. Gouvernance & Conformité (Risques Day 1)
- [ ] La cible est-elle conforme à NIS2, DORA ou au RGPD ? Y a-t-il des enquêtes réglementaires en cours ?
- [ ] La cible possède-t-elle une certification ISO 27001 en cours de validité, ou est-ce une auto-déclaration ?
- [ ] Y a-t-il des recours collectifs (class-actions) liés à des violations de données ?

## 2. Architecture & Intégration Cloud
- [ ] Utilisent-ils AWS, Azure ou du on-premise ? Quelle sera la complexité de l'intégration ?
- [ ] Ont-ils un Fournisseur d'Identité central (Okta, Entra ID), ou utilisent-ils un AD local ?
- [ ] Quelle est la dette technique ? (ex: Serveurs en fin de vie, pare-feux non patchés).

## 3. Passifs Financiers
- [ ] Quel est le coût de migration de leur infrastructure vers notre standard ?
- [ ] Y a-t-il des contrats "poison pill" avec des fournisseurs tiers (ex: frais de sortie massifs pour les fournisseurs cloud) ?

## 4. Plan d'Intégration Post-Fusion (PMI)
- **Jour 1 :** Isoler le réseau de la cible de celui de la société mère pour éviter les mouvements latéraux.
- **Jour 30 :** Déployer l'EDR et la journalisation centrale sur la cible.
- **Jour 90 :** Migrer l'IAM de la cible vers le SSO de la société mère.
