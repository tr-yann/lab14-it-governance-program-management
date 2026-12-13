[🇬🇧 Read in English](vendor-rfp-process_en.md) | 🇫🇷 Version Française

# Processus d'Achat & Appel d'Offres (RFP)

## Le Problème
Les CISO échouent lorsqu'ils achètent le mauvais outil. Cela arrive généralement parce qu'ils sautent le processus d'Appel d'Offres (RFP) et se fient au discours commercial d'un fournisseur.

## 1. Le Document RFP
Un RFP force les fournisseurs à prouver objectivement leurs capacités. Il doit inclure :
- **Exigences Métier :** "Nous devons réduire la fatigue des alertes de 40 %."
- **Exigences Techniques :** "Doit s'intégrer avec AWS CloudTrail et Active Directory."
- **Exigences de Conformité :** "Doit être hébergé dans l'UE (RGPD) et détenir la certification SOC 2 Type II."
- **Structure de Prix :** "Fournir le Coût Total de Possession (TCO) sur 3 ans."

## 2. La Matrice de Notation du Proof of Concept (PoC)
Ne faites pas confiance à la démo. Forcez le fournisseur à réaliser un PoC dans votre environnement.
| Critère | Poids | Fournisseur A | Fournisseur B |
|---|---|---|---|
| Facilité d'Intégration | 30% | 4/5 | 2/5 |
| Précision de Détection | 40% | 3/5 | 5/5 |
| TCO (3 ans) | 20% | 2/5 | 4/5 |
| SLA de Support | 10% | 5/5 | 3/5 |

## 3. Checklist de Négociation de Contrat
- **Propriété des Données :** Qui possède les données de télémétrie ? (Doit être le client).
- **Stratégie de Sortie :** Que deviennent nos données si nous annulons le contrat ?
- **Responsabilité :** Si l'outil du fournisseur échoue et que nous sommes piratés, quelle est leur responsabilité financière ? (Généralement plafonnée à 12 mois de frais).
