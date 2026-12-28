[Read in English](vendor-rfp-process_en.md) | Version Française

# Processus d'achat fournisseur et d'appel d'offres (RFP)

## Objectif
Un appel d'offres structuré permet de comparer les fournisseurs au regard d'exigences métier, techniques, de sécurité, opérationnelles et commerciales documentées. Il ne remplace ni la due diligence, ni la revue contractuelle, ni la responsabilité relative au risque.

## 1. Définir les exigences
Le RFP doit distinguer les exigences obligatoires des critères préférentiels notés et inclure :
- **Résultats métier :** définir les besoins mesurables du service et la référence initiale ; ne pas imposer un objectif de réduction en pourcentage non étayé.
- **Exigences techniques :** intégration, architecture, interopérabilité, performance, disponibilité, portabilité et réversibilité.
- **Sécurité et vie privée :** catégories de données, lieux de traitement, accès du support, sous-traitants ultérieurs, chiffrement, identité, journalisation, réponse aux incidents, gestion des vulnérabilités, rapports d'assurance et droits d'audit.
- **Contexte réglementaire :** identifier les obligations juridiques réelles du client et les preuves requises. L'hébergement dans l'UE est une exigence de localisation, et non une preuve de conformité au RGPD. SOC 2 Type II est un rapport d'assurance, pas une certification légale universelle ni un substitut aux exigences applicables.
- **Conditions commerciales :** coût total sur le cycle de vie, mise en œuvre, licences, support, renouvellement, évolution des prix, extraction des données et frais de résiliation.

## 2. Évaluation et preuve de concept
Utiliser un modèle de notation publié avec critères, pondérations, exigences de preuve et contrôles des conflits d'intérêts. Un PoC doit avoir un périmètre convenu, des critères de réussite, des règles de traitement des données, des limites de sécurité, un retour arrière et un plan de sortie. Ne pas utiliser de données personnelles de production sans autorisation et protection distinctes. Ne pas exiger de PoC lorsqu'il est disproportionné ou ne peut être conduit en sécurité.

Exemple de pondération (à définir pour chaque achat) :

| Critère | Pondération indicative |
|---|---:|
| Adéquation fonctionnelle et technique | 30 % |
| Sécurité, vie privée et assurance | 30 % |
| Intégration et exploitabilité | 20 % |
| Coût total de possession | 15 % |
| Support et réversibilité | 5 % |

## 3. Négociation contractuelle
- **Données et propriété intellectuelle :** définir la propriété, les usages autorisés, l'accès, la restitution et la suppression.
- **Audit et assurance :** définir les preuves, droits d'audit, coopération, périmètre et périodicité.
- **Réponse aux incidents :** fixer les obligations de notification, coopération, conservation des preuves et mise à jour sans supposer que les SLA contractuels remplacent les obligations légales.
- **Sous-traitants et transferts :** identifier les règles d'approbation, de notification, de localisation et les garanties de transfert.
- **Sortie et continuité :** exiger portabilité, assistance à la transition, suppression vérifiée et dispositifs de continuité.
- **Responsabilité :** négocier plafonds, exclusions, indemnités et assurances selon le service, le risque, le rapport de force et le droit applicable. Ne pas présumer d'un plafond universel équivalent à 12 mois de frais.

Conserver les preuves d'évaluation, écarts, approbations et risques résiduels.