# Lab 14: IT Governance and Program Management

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
This fictional case study assumes a global logistics company has suffered three major cyber incidents in one year. Its Board has approved a hypothetical EUR 10 million budget for a two-year Cyber Resilience Transformation Program. The exercise develops a COBIT 2019 governance structure and a PMBOK-informed programme approach; the budget, incidents and expected benefits are scenario assumptions, not client results.

## Key Features
- **IT Governance (COBIT 2019):** Mapping the governance system (EDM: Evaluate, Direct, Monitor) and defining the management objectives.
- **Program Charter (PMBOK):** Defining the project scope, stakeholders, budget, and RACI matrix.
- **Program Dashboard:** Tracking Key Performance Indicators (KPIs) and Key Risk Indicators (KRIs) for the Board.
- **Steering Committee:** A governance model showing how the CISO reports to the Board.
- **M&A Due Diligence:** A checklist to assess cyber debt before acquiring a company.
- **Post-Merger Integration (PMI):** A playbook for merging Active Directories and networks safely.
- **Security ROI:** A framework for presenting security investments as a business case to the CFO.
- **Vendor Procurement:** An RFP scoring matrix to objectively evaluate security tools.

## Repository Structure
- `01-context/`: The transformation scenario.
- `02-architecture/`: COBIT 2019 governance framework.
- `03-implementation/`: The PMP Program Charter.
- `04-operations/`: The Executive Program Dashboard.
- `05-governance/`: The Steering Committee terms of reference.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 14 : Gouvernance IT et Gestion de Programme

## Le Problème Métier
Cette étude de cas fictive suppose qu’une entreprise mondiale de logistique a subi trois incidents cyber majeurs en un an. Son Conseil a approuvé un budget hypothétique de 10 millions d’euros pour un programme de transformation de la résilience cyber sur deux ans. L’exercice élabore une structure de gouvernance COBIT 2019 et une approche de programme inspirée du PMBOK ; le budget, les incidents et les bénéfices attendus sont des hypothèses de scénario, et non des résultats clients.

## Fonctionnalités Clés
- **Gouvernance IT (COBIT 2019) :** Cartographie du système de gouvernance (EDM : Évaluer, Diriger, Surveiller) et définition des objectifs de gestion.
- **Charte de Programme (PMBOK) :** Définition de la portée du projet, des parties prenantes, du budget et de la matrice RACI.
- **Tableau de Bord de Programme :** Suivi des Indicateurs de Performance (KPI) et des Indicateurs de Risque (KRI) pour le Conseil.
- **Comité de Pilotage :** Un modèle de gouvernance montrant comment le CISO rend compte au Conseil.
- **Due Diligence M&A :** Une checklist pour évaluer la dette cyber avant d'acquérir une entreprise.
- **Intégration Post-Fusion (PMI) :** Un playbook pour fusionner les Active Directories et réseaux en toute sécurité.
- **ROI de la Sécurité :** Un cadre pour présenter les investissements de sécurité comme un business case au DAF.
- **Achat Fournisseur :** Une matrice de notation RFP pour évaluer objectivement les outils de sécurité.

## Structure du Répertoire
- `01-context/` : Le scénario de transformation.
- `02-architecture/` : Le cadre de gouvernance COBIT 2019.
- `03-implementation/` : La Charte de Programme PMP.
- `04-operations/` : Le Tableau de Bord Exécutif du Programme.
- `05-governance/` : Les termes de référence du Comité de Pilotage.

</details>


*Note : Inclut une checklist de Due Diligence Cyber M&A dans `05-governance/`.*

## M&A valuation and sensitivity analysis

- [DCF valuation methodology (EN/FR)](docs/DCF_VALUATION_METHODOLOGY.en-fr.md)
- [Deterministic DCF implementation](src/lab14/valuation.py)
- [Valuation tests](tests/test_valuation.py)

## M&A due diligence and post-merger integration governance

- [M&A enterprise due diligence and integration governance (EN)](05-governance/ma-enterprise-due-diligence-and-integration-governance.en.md)
- [Gouvernance de la due diligence M&A et de l'intégration post-fusion (FR)](05-governance/ma-enterprise-due-diligence-and-integration-governance.fr.md)

## Post-quantum migration governance / Gouvernance de la migration post-quantique

- The Steering Committee should oversee a risk-ranked cryptographic inventory, trust-root and identity priorities, supplier readiness, funded milestones, validated migrations and treatment of non-upgradable assets. Distinguish interim strengthening of conventional cryptography from post-quantum migration.
- Le Comité de pilotage doit superviser l’inventaire cryptographique priorisé par le risque, les priorités relatives aux racines de confiance et aux identités, la préparation des fournisseurs, les jalons financés, les migrations validées et le traitement des actifs non évolutifs. Distinguer le renforcement transitoire de la cryptographie conventionnelle de la migration post-quantique.

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)

## IT leadership operating model

- [CIO, DSI and CISO operating model (EN)](05-governance/it-leadership-operating-model.en.md)
- [Modèle opérationnel CIO, DSI et RSSI (FR)](05-governance/it-leadership-operating-model.fr.md)
