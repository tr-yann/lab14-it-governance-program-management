[Read in English](ma-cyber-checklist_en.md) | Version Française

# Checklist de Due Diligence Cyber (M&A)

> **Modèle illustratif de portfolio :** cette checklist est un support de préparation à une transaction hypothétique. Elle ne constitue ni la preuve d'une due diligence réalisée ni un avis juridique. L'applicabilité, le périmètre et les constats doivent être validés pour chaque opération par les spécialistes compétents.

## L'Objectif
Une acquisition peut entraîner la reprise de risques cyber, de lacunes de contrôle, d'obligations contractuelles et de coûts de remédiation. Cette checklist aide à structurer la due diligence afin d'identifier et d'évaluer les passifs potentiels avant la signature.

## 1. Gouvernance & Conformité (Risques Day 1)
- [ ] Déterminer si la cible et chaque entité ou service concerné entrent dans le champ de NIS2, DORA et du RGPD ; documenter l'analyse juridique d'applicabilité, les autorités compétentes, les enregistrements, les procédures de supervision en cours et les engagements de remédiation.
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
- **Avant la clôture :** Préserver la confidentialité de l'opération, limiter les accès de due diligence, identifier les services critiques et définir un traitement en équipe restreinte pour les données sensibles.
- **Jour 1 :** Maintenir par défaut la séparation des réseaux ; n'autoriser que des interconnexions explicitement approuvées, surveillées, justifiées par le métier et assorties d'un retour arrière.
- **Jour 30 :** Établir les inventaires des actifs et identités, l'escalade des incidents, la couverture de protection des terminaux et la télémétrie centralisée, en priorisant les actifs critiques.
- **Jour 90 :** Approuver un plan d'intégration IAM et réseau fondé sur les risques ; ne migrer qu'après réussite des tests d'identité, d'accès privilégiés, de journalisation, de résilience et de retour arrière.
