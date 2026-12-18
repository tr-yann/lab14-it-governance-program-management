[Read in English](post-merger-integration_en.md) | Version Française

# Playbook d'intégration post-fusion (PMI)

## Défi
Après une acquisition, la société mère et l'entreprise acquise peuvent disposer de réseaux, plateformes d'identité, équipes de sécurité et pratiques opérationnelles distincts. Une intégration précipitée peut créer de nouveaux chemins de confiance, perturber les services métier ou élargir la surface d'attaque.

## 1. Jour 1 : confinement, gouvernance et visibilité
- **Séparation réseau :** maintenir les réseaux séparés par défaut. N'autoriser que les connexions documentées, supervisées et approuvées par les métiers au moyen de passerelles contrôlées.
- **Sécurité des terminaux :** inventorier les types de terminaux, systèmes d'exploitation, applications critiques et agents de sécurité existants. Vérifier la compatibilité, les licences et les impacts opérationnels avant de déployer l'EDR de la société mère. Réaliser un pilote et définir un retour arrière avant tout déploiement plus large.
- **Accès privilégiés :** geler les changements non essentiels d'accès privilégiés tout en maintenant un processus contrôlé de changement d'urgence, avec approbateurs nommés, journalisation et durée limitée.
- **Responsabilités :** identifier le RSSI de l'entreprise acquise, les responsables sécurité, les fournisseurs critiques et les contacts d'incident. Conserver les collaborateurs clés lorsque leurs connaissances sont importantes pour une intégration sûre.

## 2. 30 premiers jours : journalisation centralisée et évaluation des risques
- Mettre en place une transmission sécurisée et approuvée des journaux pertinents des pare-feux, terminaux, systèmes d'identité et applications vers le dispositif de supervision de la société mère.
- Créer des détections adaptées à l'environnement acquis et valider la synchronisation horaire, l'intégrité des journaux, leur conservation et les contrôles d'accès.
- Réaliser une première évaluation des risques couvrant les services exposés, les vulnérabilités, les accès privilégiés, les dépendances tierces et les incidents en cours.

## 3. 90 premiers jours : intégration des identités et du cloud
- **Active Directory :** ne pas créer de relation d'approbation par défaut. Évaluer d'abord l'état des forêts, l'assurance de l'identité, les chemins de privilèges, les dépendances historiques et les indicateurs de compromission. Si une relation temporaire est nécessaire, en limiter strictement le périmètre, documenter son responsable et sa supervision, et définir une date d'expiration ou un plan de suppression.
- **Consolidation cloud :** inventorier les comptes, charges de travail, lieux de stockage des données et contrôles existants avant leur intégration à l'organisation mère. Tester les SCP et garde-fous sur un périmètre non productif ou limité, documenter les exceptions et prévoir un retour arrière avant tout déploiement généralisé.
- **Modèle opérationnel :** convenir de la responsabilité des services, de l'escalade, de la réponse aux incidents, de la remédiation des vulnérabilités et du reporting d'assurance entre les deux organisations.

## 4. Intégration culturelle et organisationnelle
L'intégration de la sécurité dépend autant des personnes et des connaissances opérationnelles que de la technologie.
- Définir les rôles et les droits de décision du RSSI et de l'équipe sécurité de l'entreprise acquise ; prévoir des mesures de rétention et de transition lorsque cela est pertinent.
- Organiser un exercice sur table conjoint dans les 60 premiers jours pour tester l'escalade, les communications et les responsabilités de rétablissement.
- Suivre les risques d'intégration, les décisions, les dépendances et les exceptions non résolues dans le cadre de la gouvernance du programme.
