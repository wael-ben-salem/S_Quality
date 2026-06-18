Phase 1 — Quality Analytics, Root Cause Analysis & Statistical Process Control
Présentation

La Phase 1 constitue le socle analytique de la plateforme S-Quality.

Cette phase est dédiée à l'exploitation des données industrielles afin d'améliorer la qualité des procédés de fabrication grâce aux techniques de :

Data Analytics
Statistical Process Control (SPC)
Root Cause Analysis (RCA)
Causal Inference
Machine Learning supervisé
Explainable AI

L'objectif est de transformer les données de production en informations exploitables permettant aux équipes qualité d'identifier les causes de défauts, de surveiller les procédés et de prédire les non-conformités avant qu'elles n'impactent le client.

Objectifs de la phase

Cette phase vise à répondre aux questions suivantes :

Compréhension des défauts
Pourquoi les défauts apparaissent-ils ?
Quels paramètres influencent la qualité ?
Prévention
Comment détecter les dérives le plus tôt possible ?
Comment anticiper les non-conformités ?
Aide à la décision
Quels capteurs sont réellement importants ?
Quels paramètres doivent être surveillés en priorité ?
Industrialisation
Comment transformer les analyses en outils d'aide à la décision pour les ingénieurs qualité ?
Datasets utilisés
SECOM Manufacturing Dataset

Dataset industriel de référence utilisé pour :

Root Cause Analysis
Causal Inference
Classification qualité
Explainable AI

Caractéristiques :

1567 observations
590 variables capteurs
Classification binaire :
  - Conforme
  - Défaut
Welding Quality Dataset

Dataset dédié à la surveillance statistique de procédés industriels.

Utilisé pour :

SPC
Monitoring qualité
Détection de dérives
Architecture globale de la phase
Données industrielles
          │
          ▼
Analyse exploratoire
          │
          ▼
Root Cause Analysis
          │
          ▼
Causal Inference
          │
          ▼
Classification ML
          │
          ▼
Comparaison des modèles
          │
          ▼
SPC Monitoring
          │
          ▼
Aide à la décision qualité
Notebook 01 — SECOM_RCA.ipynb
Objectif

Identifier les variables les plus influentes dans l'apparition des défauts de fabrication.

Ce notebook constitue la première étape d'investigation des causes racines.

Méthodologie
Prétraitement
Nettoyage des valeurs manquantes
Suppression des variables inutiles
Normalisation
Analyse des causes
Corrélations
Variance
Importance statistique
Classement des variables
Résultats

Production de :

root_cause_top10.csv
root_cause_full_ranking.csv

Ces fichiers identifient les capteurs les plus fortement associés aux défauts.

Apport métier

Permet aux ingénieurs qualité de :

cibler les paramètres critiques ;
réduire le temps d'investigation ;
prioriser les actions correctives.
Notebook 02 — SECOM_Causal_Inference.ipynb
Objectif

Déterminer quelles variables sont réellement causales et non simplement corrélées aux défauts.

Méthodologie

Utilisation de techniques de :

Causal Discovery
Average Treatment Effect (ATE)
Analyse des interventions
Résultats

Production de :

causal_candidate_sensors.csv
causal_ate_results.csv
Apport métier

Permet de distinguer :

Corrélation ≠ Causalité

et d'orienter les actions d'amélioration vers les véritables causes.

Notebook 03 — Welding_Quality_SPC.ipynb
Objectif

Mettre en œuvre le contrôle statistique des procédés industriels.

Analyses réalisées
Distribution des mesures
Cartes de contrôle
Détection d'instabilité
Analyse de capabilité
Résultats

Production de :

welding_spc_results.csv
Apport métier

Détection précoce :

dérives machine ;
instabilités procédés ;
risques de non-conformité.
Notebook 04 — Logistic_Regression.ipynb
Objectif

Construire un modèle prédictif simple et interprétable.

Algorithme
Logistic Regression
Métriques évaluées
Accuracy
Precision
Recall
F1-score
ROC-AUC
Résultats

Production de :

logistic_regression_results.csv
logistic_coefficients.csv
Apport métier

Les coefficients permettent de comprendre :

quelles variables augmentent le risque ;
quelles variables réduisent le risque.
Notebook 05 — CatBoost.ipynb
Objectif

Construire un modèle plus performant capable de capturer des relations non linéaires.

Algorithme
CatBoost Classifier
Analyses
Feature Importance
Classification qualité
Comparaison avec la régression logistique
Résultats

Production de :

catboost_feature_importance.csv
catboost_vs_logistic_comparison.csv
Apport métier

Amélioration significative de la détection des défauts complexes.

Notebook 06 — Gradient_Boosting_Comparison.ipynb
Objectif

Comparer plusieurs algorithmes de Machine Learning.

Modèles évalués
Logistic Regression
Gradient Boosting
CatBoost
Critères de comparaison
Accuracy
Precision
Recall
F1-score
ROC-AUC
Résultats

Production de :

best_gb_feature_importance.csv
gb_comparison_results.csv
Apport métier

Identification du meilleur modèle pour la suite du projet.

Notebook 07 — SPC_Monitoring.ipynb
Objectif

Créer un système automatisé de surveillance qualité.

Fonctionnalités
Détection de signaux SPC
Alertes statistiques
Analyse de tendance
Résultats

Production de :

spc_monitoring_results.csv
Apport métier

Permet une surveillance continue des procédés industriels.

Fichiers générés dans la phase
Données traitées
root_cause_top10.csv
root_cause_full_ranking.csv
causal_candidate_sensors.csv
causal_ate_results.csv
welding_spc_results.csv
logistic_regression_results.csv
logistic_coefficients.csv
catboost_feature_importance.csv
catboost_vs_logistic_comparison.csv
best_gb_feature_importance.csv
gb_comparison_results.csv
spc_monitoring_results.csv
Technologies utilisées
Data Science
Pandas
NumPy
SciPy
Visualisation
Matplotlib
Seaborn
Machine Learning
Scikit-Learn
CatBoost
Gradient Boosting
Explainable AI
Feature Importance
Correlation Analysis
Causal Inference
Compétences démontrées

Cette phase démontre la maîtrise de :

Data Cleaning industriel
Analyse statistique avancée
Root Cause Analysis
Causal AI
Statistical Process Control
Classification supervisée
Explainable AI
Monitoring qualité
Contribution au projet S-Quality

Cette phase constitue la base analytique de l'ensemble de la plateforme.

Les connaissances extraites ici sont réutilisées dans les phases suivantes :

Vision industrielle
Maintenance prédictive
NLP qualité
RAG
Agentic AI
LLM spécialisés qualité
Conclusion

La Phase 1 transforme les données brutes de fabrication en connaissances exploitables par les ingénieurs qualité.

Elle permet d'identifier les causes racines, de surveiller les procédés, de prédire les défauts et de construire les fondations analytiques nécessaires aux modules avancés de S-Quality.