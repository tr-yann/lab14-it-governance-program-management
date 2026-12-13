[🇫🇷 Lire en Français](vendor-rfp-process_fr.md) | 🇬🇧 English Version

# Vendor Procurement & RFP Process

## The Problem
CISOs fail when they buy the wrong tool. This usually happens because they skip the Request for Proposal (RFP) process and rely on a vendor's sales pitch. 

## 1. The RFP Document
An RFP forces vendors to prove their capabilities objectively. It must include:
- **Business Requirements:** "We need to reduce alert fatigue by 40%."
- **Technical Requirements:** "Must integrate with AWS CloudTrail and Active Directory."
- **Compliance Requirements:** "Must be hosted in the EU (GDPR) and hold SOC 2 Type II."
- **Pricing Structure:** "Provide 3-year Total Cost of Ownership (TCO)."

## 2. The Proof of Concept (PoC) Scoring Matrix
Do not trust the demo. Force the vendor to run a PoC in your environment.
| Criteria | Weight | Vendor A | Vendor B |
|---|---|---|---|
| Ease of Integration | 30% | 4/5 | 2/5 |
| Detection Accuracy | 40% | 3/5 | 5/5 |
| TCO (3 years) | 20% | 2/5 | 4/5 |
| Support SLA | 10% | 5/5 | 3/5 |

## 3. Contract Negotiation Checklist
- **Data Ownership:** Who owns the telemetry data? (Must be the client).
- **Exit Strategy:** What happens to our data if we cancel the contract?
- **Liability:** If the vendor's tool fails and we get breached, what is their financial liability? (Usually capped at 12 months of fees).
