# Phase 3 – Computer Vision for Industrial Quality Inspection

## Présentation

Cette phase est dédiée à la vision industrielle appliquée au contrôle qualité.

L'objectif est d'automatiser l'inspection visuelle des produits manufacturés grâce aux techniques de Deep Learning et Computer Vision.

Les modèles développés permettent :

- la détection automatique de défauts ;
- la classification de pièces conformes ou non conformes ;
- l'identification de différents types d'anomalies de surface ;
- la réduction des erreurs d'inspection humaine ;
- l'amélioration de la traçabilité qualité.

Cette phase constitue le module de **Vision Intelligence** de la plateforme S-Quality.

---

# Objectifs de la phase

Cette phase répond aux problématiques suivantes :

### Inspection automatique

- Une pièce est-elle conforme ?
- Un défaut est-il présent ?

### Classification des défauts

- Quel type de défaut est observé ?
- Quelle est sa catégorie ?

### Réduction des coûts qualité

- Diminuer les contrôles manuels
- Réduire les rebuts
- Détecter les défauts plus tôt

### Digitalisation du contrôle qualité

- Standardisation de l'inspection
- Contrôle temps réel
- Traçabilité des résultats

---

# Architecture globale

```text
Image industrielle
        │
        ▼
Prétraitement
        │
        ▼
CNN / Deep Learning
        │
        ▼
Classification
        │
        ▼
Détection défaut
        │
        ▼
Décision qualité
```

---

# Datasets utilisés

## Manufacturing Inspection Dataset

Utilisé pour :

- classification binaire ;
- inspection visuelle industrielle.

Classes :

```text
OK
DEFECT
```

---

## Surface Crack Dataset

Dataset spécialisé dans la détection de fissures.

Classes :

```text
Crack
No Crack
```

---

## NEU Surface Defect Database

Dataset industriel de référence pour l'acier laminé.

Défauts :

```text
Crazing
Inclusion
Patches
Pitted Surface
Rolled-In Scale
Scratches
```

---

## ImageNet

Utilisé indirectement via le Transfer Learning ResNet50.

---

# Notebook 01 — Manufacturing_Inspection_CNN.ipynb

## Objectif

Construire un premier modèle CNN capable de distinguer :

```text
OK
DEFECT
```

sur des pièces manufacturées.

---

## Architecture

CNN personnalisé :

```text
Conv2D
↓
MaxPooling
↓
Conv2D
↓
MaxPooling
↓
Dense
↓
Sigmoid
```

---

## Analyses réalisées

- Prétraitement des images
- Data Augmentation
- Entraînement CNN
- Évaluation classification

---

## Résultats générés

```text
manufacturing_cnn_predictions.csv
```

---

## Apport métier

Validation de la faisabilité du contrôle qualité automatisé.

---

# Notebook 02 — Surface_Crack_Detection.ipynb

## Objectif

Détecter automatiquement les fissures de surface.

---

## Cas d'usage

Inspection de :

- pièces métalliques ;
- structures industrielles ;
- composants critiques.

---

## Fonctionnalités

- Classification Crack / No Crack
- Analyse de robustesse
- Évaluation détaillée

---

## Résultats générés

```text
crack_predictions.csv
```

---

## Apport métier

Prévention des défaillances structurelles.

---

# Notebook 03 — NEU_Defect_Classification.ipynb

## Objectif

Classer automatiquement plusieurs catégories de défauts industriels.

---

## Dataset

NEU Surface Defect Database

Classes :

```text
Crazing
Inclusion
Patches
Pitted Surface
Rolled-In Scale
Scratches
```

---

## Méthodologie

- Prétraitement
- CNN multi-classes
- Évaluation détaillée

---

## Résultats générés

```text
neu_predictions.csv
```

---

## Apport métier

Identification automatique de la nature exacte du défaut.

---

# Notebook 04 — Transfer_Learning_ResNet.ipynb

## Objectif

Améliorer les performances du CNN grâce au Transfer Learning.

---

## Backbone

```text
ResNet50
```

Pré-entraîné sur :

```text
ImageNet
```

---

## Pipeline

```text
ResNet50
↓
GlobalAveragePooling
↓
Dense
↓
Dropout
↓
Classification
```

---

## Étapes réalisées

### Feature Extraction

Gel du backbone.

### Fine-Tuning

Réentraînement partiel des couches profondes.

---

## Résultats générés

```text
manufacturing_resnet50_predictions.csv
```

---

## Apport métier

Obtention d'une précision proche du niveau industriel.

---

# Comparaison des approches

| Notebook | Domaine | Sortie |
|----------|----------|---------|
| 01 | CNN Baseline | OK / DEFECT |
| 02 | Crack Detection | Crack / No Crack |
| 03 | Multi-Class Defect | 6 défauts |
| 04 | Transfer Learning | Inspection avancée |

---

# Fichiers générés

```text
manufacturing_cnn_predictions.csv

crack_predictions.csv

neu_predictions.csv

manufacturing_resnet50_predictions.csv
```

---

# Visualisations produites

Les notebooks génèrent automatiquement :

```text
Distribution des classes
Exemples d'images
Courbes d'apprentissage
Matrices de confusion
Courbes ROC
Analyse des erreurs
```

---

# Technologies utilisées

## Computer Vision

- OpenCV
- Pillow

## Deep Learning

- TensorFlow
- Keras

## Architectures

- CNN
- ResNet50

## Visualisation

- Matplotlib
- Seaborn

---

# Compétences démontrées

Cette phase démontre la maîtrise de :

- Computer Vision
- Industrial Inspection
- Deep Learning
- Transfer Learning
- Classification multi-classes
- Data Augmentation
- Évaluation de modèles visuels

---

# Contribution au projet S-Quality

Cette phase constitue le module d'inspection visuelle intelligente de la plateforme.

Les résultats peuvent être intégrés :

- aux tableaux de bord qualité ;
- aux systèmes SPC ;
- aux workflows QRQC ;
- aux agents IA ;
- au chatbot qualité.

---

# Livrables S-Quality couverts

| ID | Livrable |
|------|------|
| Inspection CNN | Classification visuelle industrielle |
| Crack Detection | Détection de fissures |
| NEU Classification | Classification multi-défauts |
| Transfer Learning | Inspection avancée ResNet50 |

---

# Conclusion

La Phase 3 apporte à S-Quality une capacité complète d'inspection visuelle automatisée.

Grâce aux CNN et au Transfer Learning, les modèles développés permettent de détecter et classifier efficacement les défauts industriels, réduisant ainsi les coûts de contrôle qualité tout en améliorant la fiabilité des inspections.