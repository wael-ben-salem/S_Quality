# Phase 4 – Advanced Industrial Vision, Segmentation & Anomaly Detection

## Présentation

Cette phase constitue le module de vision industrielle avancée de la plateforme **S-Quality**.

Contrairement à la phase précédente, centrée sur la classification d'images, cette phase vise à répondre à des problématiques plus complexes :

- localisation précise des défauts ;
- détection d'anomalies sans labels ;
- inspection de cartes électroniques ;
- comparaison de produits visuellement similaires ;
- génération synthétique de défauts ;
- inspection assistée par modèles multimodaux.

Cette phase représente l'état de l'art de l'IA appliquée au contrôle qualité industriel.

---

# Objectifs de la phase

Les notebooks de cette phase répondent aux questions suivantes :

### Localisation

- Où se situe exactement le défaut ?

### Inspection avancée

- Quel est le contour du défaut ?
- Quelle est sa surface ?

### Anomalies inconnues

- Ce produit est-il anormal même si le défaut n'a jamais été observé ?

### Inspection PCB

- Quels composants présentent des défauts ?

### Similarité

- Deux pièces sont-elles identiques ?

### Génération

- Peut-on créer artificiellement des défauts pour enrichir les datasets ?

### Vision-Language

- Peut-on détecter des défauts sans réentraîner un modèle ?

---

# Architecture globale

```text
Images industrielles
         │
         ▼
Segmentation
(Kolektor)
         │
         ▼
Object Detection
(DeepPCB + YOLOv8)
         │
         ▼
Anomaly Detection
(MVTec)
         │
         ▼
Unsupervised Detection
(Isolation Forest)
         │
         ▼
Metric Learning
(Siamese Network)
         │
         ▼
Synthetic Data Generation
(DCGAN)
         │
         ▼
Zero-Shot Inspection
(CLIP)
```

---

# Datasets utilisés

## KolektorSDD

Dataset industriel spécialisé dans :

```text
Segmentation de défauts de surface
```

---

## DeepPCB

Dataset d'inspection de circuits imprimés.

Utilisé pour :

```text
Object Detection
PCB Defect Detection
```

---

## MVTec AD

Dataset de référence mondiale pour :

```text
Industrial Anomaly Detection
```

Catégories :

- bottle
- cable
- capsule
- hazelnut
- metal_nut
- screw
- transistor
- zipper
- etc.

---

## Données SECOM

Utilisées pour :

```text
Isolation Forest
```

---

## Paires de similarité

Utilisées pour :

```text
Siamese Network
```

---

## Dataset synthétique

Utilisé pour :

```text
DCGAN
```

---

# Notebook 01 — KolektorSDD_Segmentation.ipynb

## Objectif

Segmenter automatiquement les défauts présents sur des surfaces industrielles.

---

## Architecture

```text
U-Net
```

ou architecture de segmentation équivalente.

---

## Fonctionnalités

- localisation pixel par pixel ;
- extraction du contour du défaut ;
- calcul de surface.

---

## Résultats générés

```text
kolektor_predictions.csv
```

---

## Apport métier

Permet de quantifier précisément les défauts.

---

# Notebook 02 — DeepPCB_YOLOv8.ipynb

## Objectif

Détecter automatiquement les défauts présents sur des cartes électroniques.

---

## Architecture

```text
YOLOv8
```

---

## Défauts détectés

Exemples :

```text
Missing Hole
Mouse Bite
Open Circuit
Short Circuit
Spur
Spurious Copper
```

---

## Résultats générés

```text
deeppcb_predictions.csv
pku_market_pcb_predictions.csv
```

---

## Apport métier

Inspection automatisée des PCB.

---

# Notebook 03 — MVTec_Anomaly_Detection.ipynb

## Objectif

Détecter des anomalies sans disposer d'exemples de défauts pour chaque catégorie.

---

## Méthodologie

- reconstruction ;
- score d'anomalie ;
- détection outlier.

---

## Résultats générés

```text
mvtec_anomaly_scores.csv
mvtec_category_metrics.csv
mvtec_dataset_summary.csv
```

---

## Apport métier

Détection d'anomalies inédites.

---

# Notebook 04 — Isolation_Forest.ipynb

## Objectif

Détecter automatiquement des observations anormales dans les données industrielles.

---

## Algorithme

```text
Isolation Forest
```

---

## Résultats générés

```text
isolation_forest_anomalies.csv
isolation_forest_top_anomalies.csv
```

---

## Apport métier

Surveillance non supervisée des procédés.

---

# Notebook 05 — Siamese_Network.ipynb

## Objectif

Comparer deux produits et mesurer leur similarité visuelle.

---

## Architecture

```text
Siamese Neural Network
```

---

## Fonctionnalités

- apprentissage métrique ;
- distance entre produits ;
- détection de différences visuelles.

---

## Résultats générés

```text
siamese_pairs.csv
siamese_pair_predictions.csv
```

---

## Apport métier

Contrôle de conformité par comparaison.

---

# Notebook 06 — DCGAN_Defects.ipynb

## Objectif

Générer artificiellement des défauts industriels.

---

## Architecture

```text
DCGAN
```

---

## Fonctionnalités

- génération synthétique ;
- augmentation de données ;
- enrichissement datasets rares.

---

## Apport métier

Réduction du problème de manque de données.

---

# Notebook 07 — CLIP_ZeroShot.ipynb

## Objectif

Tester l'inspection qualité sans entraînement spécifique.

---

## Architecture

```text
OpenAI CLIP
```

---

## Fonctionnement

Comparaison :

```text
Image
↔
Description textuelle
```

Exemples :

```text
"good surface"
"cracked surface"
"defective PCB"
```

---

## Résultats générés

```text
clip_zero_shot_results.csv
```

---

## Apport métier

Inspection flexible sur nouveaux défauts.

---

# Comparaison des approches

| Notebook | Domaine |
|----------|----------|
| Kolektor | Segmentation |
| YOLOv8 | Object Detection |
| MVTec | Anomaly Detection |
| Isolation Forest | Unsupervised Detection |
| Siamese | Similarity Learning |
| DCGAN | Synthetic Data |
| CLIP | Zero-Shot Vision |

---

# Fichiers générés

```text
kolektor_predictions.csv

deeppcb_predictions.csv
pku_market_pcb_predictions.csv

mvtec_anomaly_scores.csv
mvtec_category_metrics.csv
mvtec_dataset_summary.csv

isolation_forest_anomalies.csv
isolation_forest_top_anomalies.csv

siamese_pairs.csv
siamese_pair_predictions.csv

clip_zero_shot_results.csv
```

---

# Technologies utilisées

## Computer Vision

- OpenCV
- Pillow

## Deep Learning

- TensorFlow
- PyTorch

## Architectures

- U-Net
- YOLOv8
- Siamese Network
- DCGAN
- CLIP

## Anomaly Detection

- Isolation Forest
- MVTec AD

---

# Compétences démontrées

Cette phase démontre la maîtrise de :

- Segmentation d'images
- Object Detection
- Industrial Anomaly Detection
- Metric Learning
- Generative AI
- Zero-Shot Learning
- Computer Vision avancée

---

# Contribution au projet S-Quality

Cette phase apporte à S-Quality les capacités d'inspection industrielle les plus avancées :

- localisation précise des défauts ;
- détection d'anomalies inconnues ;
- inspection de PCB ;
- comparaison automatique de pièces ;
- génération de données synthétiques ;
- inspection multimodale.

---

# Conclusion

La Phase 4 représente le niveau avancé de la vision industrielle dans S-Quality.

Elle combine segmentation, détection d'objets, détection d'anomalies, apprentissage métrique, génération d'images et modèles vision-langage afin de couvrir un large spectre de problématiques industrielles réelles.
