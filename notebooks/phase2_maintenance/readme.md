Phase 2 – Predictive Maintenance & Remaining Useful Life
# Phase 2 – Predictive Maintenance & Prognostics

## Présentation

Cette phase est consacrée à la maintenance prédictive industrielle.

L'objectif est d'anticiper les défaillances avant qu'elles ne provoquent :

- des arrêts de production ;
- des pertes de qualité ;
- des coûts de maintenance élevés ;
- des indisponibilités d'équipements.

Les modèles développés permettent de passer d'une maintenance réactive à une maintenance prédictive basée sur les données.

---

# Objectifs de la phase

Cette phase vise à répondre aux questions suivantes :

### Détection des pannes

- Une machine risque-t-elle de tomber en panne ?

### Estimation de durée de vie

- Combien de temps reste-t-il avant la défaillance ?

### Prévision des tendances

- Comment évolueront les indicateurs critiques dans le futur ?

### Aide à la maintenance

- Quand intervenir ?
- Quelle machine prioriser ?
- Quel composant surveiller ?

---

# Datasets utilisés

## AI4I 2020 Predictive Maintenance Dataset

Dataset industriel utilisé pour la prédiction des pannes.

Variables principales :

- Air Temperature
- Process Temperature
- Rotational Speed
- Torque
- Tool Wear

Variable cible :

```text
Machine Failure
NASA CMAPSS

Dataset de référence mondiale pour le Remaining Useful Life (RUL).

Contient :

séries temporelles moteur ;
capteurs de fonctionnement ;
cycles de vie complets jusqu'à panne.

Utilisé pour :

LSTM
TCN
TimesNet
SECOM Forecasting Dataset

Variables industrielles historiques utilisées pour la prévision temporelle.

Architecture globale
Capteurs industriels
          │
          ▼
Détection de panne
(AI4I)
          │
          ▼
Estimation RUL
(CMAPSS)
          │
          ▼
Forecasting
(Prophet)
          │
          ▼
Planification maintenance
Notebook 01 — AI4I_Predictive.ipynb
Objectif

Prédire automatiquement les défaillances machines.

Techniques utilisées
Classification supervisée
Random Forest
Gradient Boosting
Analyse d'importance des variables
Résultats générés
ai4i_predictions.csv
ai4i_feature_importance.csv
ai4i_model_comparison.csv
Apport métier

Permet d'identifier les machines à risque avant apparition d'une panne.

Notebook 02 — NASA_CMAPSS_LSTM.ipynb
Objectif

Estimer le Remaining Useful Life (RUL) à l'aide des réseaux LSTM.

Architecture
Capteurs
   ↓
LSTM
   ↓
Dense
   ↓
RUL
Résultats générés
cmapss_lstm_rul_predictions.csv
cmapss_lstm_anomaly_results.csv
Apport métier

Permet d'anticiper les opérations de maintenance.

Notebook 03 — NASA_CMAPSS_TimesNet.ipynb
Objectif

Tester une architecture moderne spécialisée séries temporelles.

Architecture
TimesNet

Architecture récente développée pour :

forecasting ;
anomaly detection ;
prognostics.
Résultats générés
cmapss_timesnet_vs_lstm_predictions.csv
cmapss_timesnet_model_comparison.csv
cmapss_timesnet_dataset_comparison.csv
Apport métier

Évaluation des architectures Deep Learning de nouvelle génération.

Notebook 04 — NASA_CMAPSS_TCN.ipynb
Objectif

Prédire le RUL avec Temporal Convolutional Networks.

Architecture
TCN

Alternative aux LSTM :

plus rapide ;
parallélisable ;
stable sur longues séquences.
Résultats générés
cmapss_tcn_vs_lstm_predictions.csv
cmapss_tcn_model_comparison.csv
cmapss_tcn_dataset_comparison.csv
Apport métier

Comparaison des performances RUL selon les architectures.

Notebook 05 — Prophet_Forecast.ipynb
Objectif

Prévoir l'évolution future d'un indicateur qualité ou maintenance.

Algorithme
Facebook Prophet
Fonctionnalités
tendance ;
saisonnalité ;
prévisions futures ;
intervalles de confiance.
Résultats générés
secom_prophet_forecast.csv
secom_prophet_horizon_predictions.csv
Apport métier

Planification proactive des interventions.

Comparaison des approches
Notebook	Type
AI4I	Classification
LSTM	RUL
TimesNet	RUL
TCN	RUL
Prophet	Forecasting
Fichiers générés
ai4i_predictions.csv
ai4i_feature_importance.csv
ai4i_model_comparison.csv

cmapss_lstm_rul_predictions.csv
cmapss_lstm_anomaly_results.csv

cmapss_tcn_vs_lstm_predictions.csv
cmapss_tcn_model_comparison.csv
cmapss_tcn_dataset_comparison.csv

cmapss_timesnet_vs_lstm_predictions.csv
cmapss_timesnet_model_comparison.csv
cmapss_timesnet_dataset_comparison.csv

secom_prophet_forecast.csv
secom_prophet_horizon_predictions.csv
Technologies utilisées
Data Science
Pandas
NumPy
Machine Learning
Scikit-Learn
Deep Learning
TensorFlow
Keras
LSTM
TCN
TimesNet
Forecasting
Prophet
Compétences démontrées

Cette phase démontre la maîtrise de :

Predictive Maintenance
Remaining Useful Life (RUL)
Time Series Forecasting
Deep Learning temporel
Industrial AI
Prognostics & Health Management (PHM)
Contribution au projet S-Quality

Cette phase apporte la dimension maintenance prédictive de la plateforme.

Les résultats peuvent être intégrés :

aux tableaux de bord qualité ;
aux alertes de maintenance ;
aux modules Agentic AI ;
au chatbot qualité ;
aux futurs systèmes de recommandation.
Conclusion

La Phase 2 permet de transformer les données capteurs en informations décisionnelles pour la maintenance industrielle.