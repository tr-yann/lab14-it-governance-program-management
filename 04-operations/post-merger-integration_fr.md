[🇬🇧 Read in English](post-merger-integration_en.md) | 🇫🇷 Version Française

# Playbook d'Intégration Post-Fusion (PMI)

## Le Problème
Vous avez acheté une nouvelle entreprise. Au Jour 1, vous avez deux réseaux séparés, deux Active Directories et deux équipes de sécurité. Si vous précipitez l'intégration, vous créez d'immenses voies de mouvement latéral pour les attaquants.

## 1. Jour 1 : Isolation & Visibilité
- **Isolation Réseau :** Ne connectez pas directement le réseau de l'entreprise acquise à celui de la société mère. Utilisez une DMZ ou un pare-feu intermédiaire.
- **Déploiement EDR :** Assurez-vous que l'EDR de la société mère est installé de force sur tous les terminaux de la cible immédiatement.
- **Gel des Identités :** Gelez tous les changements d'accès privilégiés dans l'entreprise acquise jusqu'à ce qu'ils soient audités.

## 2. Jour 30 : Journalisation Centralisée
- Acheminez les logs de l'entreprise acquise (pare-feux, OS, applis) vers le SIEM de la société mère.
- Créez des règles de détection spécifiques à l'environnement de l'entreprise acquise (ils peuvent avoir des vecteurs de menace différents).

## 3. Jour 90 : Fusion des Identités & du Cloud
- **Approbation Active Directory :** Établissez une approbation unidirectionnelle entre l'AD parent et l'AD enfant. Ne fusionnez pas les domaines immédiatement.
- **Consolidation Cloud :** Si l'entreprise acquise utilise AWS, connectez leurs comptes à l'AWS Organization de la société mère. Appliquez les SCPs (Service Control Policies) de la maison mère pour imposer les garde-fous.

## 4. L'Intégration "Culturelle"
La sécurité n'est pas seulement technique.
- Ne licenciez pas le CISO de l'entreprise acquise au Jour 1. Il sait où sont les problèmes cachés.
- Organisez un exercice de crise conjoint (simulation) dans les 60 premiers jours pour bâtir la confiance entre les deux équipes de sécurité.
