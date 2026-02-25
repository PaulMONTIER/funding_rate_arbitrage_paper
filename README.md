# Funding Rate Arbitrage Paper

Article académique sur l'arbitrage de funding rate dans les contrats perpétuels de cryptomonnaies.

## Description

Ce projet analyse la stratégie d'arbitrage de funding rate sur six années de données (2020-2026), couvrant cinq cycles de marché distincts. L'étude examine la profitabilité d'une position delta-neutre qui capte les paiements de funding tout en restant isolée des mouvements de prix.

## Contenu

- **pdf.py** : Script de génération du PDF académique
- **Funding_Rate_Arbitrage_Research.ipynb** : Notebook Jupyter avec l'analyse complète
- **Funding_Rate_Arbitrage_Simple.ipynb** : Version simplifiée de l'analyse
- **figures/** : Figures et graphiques générés
- **funding_rate_arbitrage_paper.pdf** : Document PDF final

## Méthodologie

- Hidden Markov Model (HMM) à 3 états pour la détection de régimes
- Validation walk-forward sur données out-of-sample
- Tests statistiques robustes (Newey-West HAC, block bootstrap)
- Analyse du yield stacking avec stETH

## Génération du PDF

```bash
python pdf.py
```

## Dépendances

Voir `requirements.txt` pour la liste complète des dépendances Python.

## Licence

Projet académique - Février 2026
