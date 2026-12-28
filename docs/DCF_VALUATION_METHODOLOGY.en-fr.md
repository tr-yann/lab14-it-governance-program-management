# DCF valuation and sensitivity model / Modèle de valorisation DCF et d'analyse de sensibilité

## Purpose / Objectif

This deterministic model calculates an illustrative discounted cash flow (DCF), an enterprise-to-equity value bridge and a sensitivity grid. It supports M&A analysis but is not a fairness opinion, investment recommendation, transaction price or substitute for qualified financial advice.

Ce modèle déterministe calcule une actualisation illustrative des flux de trésorerie (DCF), un passage de la valeur d'entreprise à la valeur des capitaux propres et une grille de sensibilité. Il soutient l'analyse M&A sans constituer une opinion d'équité, une recommandation d'investissement, un prix de transaction ou un substitut à un conseil financier qualifié.

## Method / Méthode

- Annual free cash flows are discounted at the specified rate, assuming end-of-period cash flows.
- Terminal value uses a Gordon growth formula and is discounted to the valuation date.
- Enterprise value is the sum of the present value of forecast cash flows and terminal value.
- Equity value is enterprise value less net debt. Negative net debt therefore increases equity value.
- Sensitivity analysis varies discount rate and terminal growth rate. Every pair must satisfy the model's validity constraints.

- Les flux annuels sont actualisés au taux spécifié, en supposant des flux en fin de période.
- La valeur terminale utilise une formule de croissance de Gordon et est actualisée à la date d'évaluation.
- La valeur d'entreprise correspond à la somme des valeurs actuelles des flux prévisionnels et de la valeur terminale.
- La valeur des capitaux propres correspond à la valeur d'entreprise diminuée de la dette nette. Une dette nette négative augmente donc la valeur des capitaux propres.
- L'analyse de sensibilité fait varier le taux d'actualisation et le taux de croissance terminale. Chaque couple doit respecter les contraintes de validité.

## Required professional judgement / Jugement professionnel requis

The model does not estimate WACC, forecast cash flows, select comparables, adjust for control premiums, minority interests, leases, pension deficits, contingent liabilities, transaction costs, FX or tax unless these are explicitly incorporated in the inputs or a separately documented model. The analyst must justify the forecast period, cash-flow definition, discount rate, terminal growth, currency, nominal/real consistency and net-debt bridge.

Le modèle n'estime pas le CMPC/WACC, ne prévoit pas les flux, ne sélectionne pas les comparables et n'ajuste pas automatiquement les primes de contrôle, intérêts minoritaires, locations, déficits de retraite, passifs éventuels, coûts de transaction, change ou fiscalité, sauf intégration explicite dans les entrées ou dans un modèle séparé documenté. L'analyste doit justifier la période de prévision, la définition des flux, le taux d'actualisation, la croissance terminale, la devise, la cohérence nominal/réel et le passage par la dette nette.

## Validation / Validation

Tests cover the enterprise/equity bridge, negative net debt, sensitivity monotonicity for the tested cases, terminal growth constraints, non-finite inputs and empty sensitivity grids. Tests establish code behaviour, not the validity of any real valuation.

Les tests couvrent le passage valeur d'entreprise/capitaux propres, la dette nette négative, la cohérence des sensibilités dans les cas testés, les contraintes de croissance terminale, les entrées non finies et les grilles vides. Ils vérifient le comportement du code, et non la validité d'une valorisation réelle.

## Data integrity / Intégrité des données

Use only clearly labelled fictional or properly sourced public inputs. Record source date, currency, units, accounting adjustments, assumptions and reviewer. Never publish confidential transaction or client information.
