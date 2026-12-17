# Bilan du TP11 - MLOps dans le cloud Azure

## Parcours suivi

- Parcours A demarre en region `switzerlandnorth`. Espace de travail,
  cluster, donnees et environnement crees avec succes (A2 a A4).
- Bascule vers le parcours B a l'etape A5. Deux jobs Azure ont echoue
  avec `503 / ContainerRegistryNotAvailable`. La verification du registre
  a aussi renvoye l'erreur Microsoft Entra `AADSTS500014`.
- Groupe Azure `rg-tp-mlops` supprime. Verification : `az group exists`
  a retourne `false`.

## Verification locale

| Mesure | Resultat |
|---|---:|
| Configurations YAML valides apres correction | 8/8 |
| F1 modele v1 | 0.8636 |
| Probabilite de fraude de Mme Benali, v1 | 0.8899 |
| F1 modele v2 | 0.8594 |
| Probabilite de fraude de Mme Benali, v2 | 0.8917 |

## Deploiement local

| Test | Resultat |
|---|---|
| 100 % bleu, avant la bascule | 20 reponses HTTP 200, proba 0.8899, mediane 108 ms |
| Repartition 90/10 sur 200 appels | 182 bleu, 18 vert, toutes HTTP 200, mediane 82 ms |
| Appel force vers vert | HTTP 200, proba 0.8917 |
| Retour a 100 % bleu | 20 reponses HTTP 200, proba 0.8899, mediane 82 ms |
| Montant de -5 | HTTP 200, proba 0.0011 |

L'appel avec un montant negatif est accepte : le service ne verifie pas
que le montant est positif.

## Couts et arret

- Estimation du scenario cloud de l'enonce : 1.36 USD.
- Estimation pour un endpoint oublie pendant un mois : 198.56 USD.
- Cout Azure reel avant la bascule : non releve.
- Serveur MLflow, services bleu et vert et repartiteur arretes.
  Aucun service en ecoute sur les ports 5000, 5010, 5011 et 5012.
