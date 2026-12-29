# ApplyLedger

En cours · archive

Importez les courriels via Gmail en lecture seule ou MBOX, avec SQLite local et rapports Excel.

## Problème
Les réponses se perdent entre fils et comptes de messagerie.

## Solution
Classification par règles et dédoublonnage alimentent un rapport Excel, sans base de messagerie cloud.

## Vérification
7 tests d’origine réussis et export Excel synthétique réussi. Gmail et Windows non vérifiés.

## Démonstration locale
Installez les dépendances puis lancez la démo synthétique, sans vrai courriel.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## Limites et feuille de route
Récupérer la version locale récente et valider OAuth, Windows et la classification. Pas de garantie de production.
