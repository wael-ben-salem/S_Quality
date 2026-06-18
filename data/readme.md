# S-Quality — Dataset Inventory & Usage

## 1. Project Context

**S-Quality** is an AI-oriented industrial quality management project.
The objective is to build a complete data foundation for:

* statistical quality control;
* defect detection;
* anomaly detection;
* predictive maintenance;
* computer vision inspection;
* RAG-based quality assistant;
* technical document understanding;
* incident analysis and recommendation generation.

The collected datasets are organized into four main families:

```text
data/raw/
├── quality/
├── maintenance/
├── vision/
└── text/
```

---

## 2. Final Dataset Structure

```text
S-Quality/
└── data/
    ├── data_inventory.csv
    └── raw/
        ├── quality/
        │   ├── secom/
        │   ├── welding_quality/
        │   └── spc_monitoring/
        │
        ├── maintenance/
        │   ├── ai4i2020/
        │   └── nasa_cmapss/
        │
        ├── vision/
        │   ├── manufacturing_inspection/
        │   ├── neu_surface_defect/
        │   ├── kolektorsdd/
        │   ├── dagm2007/
        │   ├── magnetic_tile_defect/
        │   ├── pcb_defect/
        │   │   ├── deeppcb/
        │   │   └── pku_market_pcb_enhanced/
        │   ├── mvtec_ad/
        │   └── surface_crack_detection/
        │
        └── text/
            ├── incident_management/
            ├── customer_support_tickets/
            ├── nasa_lessons_learned/
            └── buildingsmart_ifc_samples/
```

---

# 3. Quality / SPC Datasets

These datasets are used for statistical quality control, numerical defect monitoring, anomaly detection and process analysis.

## 3.1 SECOM Dataset

**Source:**
https://archive.ics.uci.edu/dataset/179/secom

**Local path:**

```text
data/raw/quality/secom/
```

**Description:**
SECOM is a semiconductor manufacturing dataset containing many sensor measurements collected during production. It is useful for studying the relationship between process variables and product quality.

**Use in S-Quality:**

* quality classification;
* defect prediction;
* feature selection;
* anomaly detection;
* PCA analysis;
* process monitoring.

**Possible models:**

* Logistic Regression;
* Random Forest;
* XGBoost;
* Isolation Forest;
* PCA;
* Autoencoder for anomaly detection.

---

## 3.2 Welding Quality Dataset

**Source:**
https://github.com/cht649765744/Data-manufacture-system-quality-control-/blob/master/welding_data(1).csv

**Local path:**

```text
data/raw/quality/welding_quality/
```

**Description:**
This dataset contains numerical welding quality data with several process features and quality labels.

**Use in S-Quality:**

* welding quality prediction;
* feature engineering;
* PCA analysis;
* Shewhart control charts;
* statistical process control;
* detection of unstable production behavior.

**Possible models:**

* PCA;
* Decision Tree;
* Random Forest;
* SVM;
* Control Charts;
* Isolation Forest.

---

## 3.3 Statistical Process Control Monitoring Dataset

**Source:**
https://github.com/Andrei-Sumin/Statistical-Process-Control-for-Quality-Monitoring

**Local path:**

```text
data/raw/quality/spc_monitoring/
```

**Description:**
This dataset/repository focuses on quality monitoring using statistical process control and manufacturing inspection data.

**Use in S-Quality:**

* SPC dashboards;
* control limits;
* defect rate monitoring;
* process drift detection;
* visual and numerical quality analysis.

**Possible models / methods:**

* Shewhart chart;
* X-bar chart;
* R chart;
* EWMA;
* CUSUM;
* anomaly detection.

---

# 4. Predictive Maintenance Datasets

These datasets are used for machine failure prediction, degradation analysis and Remaining Useful Life estimation.

## 4.1 AI4I 2020 Predictive Maintenance Dataset

**Source:**
https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020

**Local path:**

```text
data/raw/maintenance/ai4i2020/
```

**Description:**
AI4I 2020 is a synthetic predictive maintenance dataset containing machine operating conditions, product type, process parameters and machine failure labels.

**Use in S-Quality:**

* machine failure prediction;
* predictive maintenance dashboard;
* risk scoring;
* early warning system;
* maintenance recommendation.

**Possible models:**

* Logistic Regression;
* Random Forest;
* XGBoost;
* LightGBM;
* SVM;
* Neural Network.

---

## 4.2 NASA CMAPSS Dataset

**Sources used / considered:**

* https://www.kaggle.com/datasets/behrad3d/nasa-cmaps
* https://www.kaggle.com/datasets/bishals098/nasa-turbofan-engine-degradation-simulation
* https://www.kaggle.com/datasets/bishals098/nasa-cmapss-2-engine-degradation

**Local path:**

```text
data/raw/maintenance/nasa_cmapss/
```

**Description:**
NASA CMAPSS contains turbofan engine degradation data. It is widely used for Remaining Useful Life prediction and predictive maintenance experiments.

**Use in S-Quality:**

* Remaining Useful Life prediction;
* degradation monitoring;
* engine health score;
* maintenance planning;
* failure risk estimation.

**Possible models:**

* Linear Regression;
* Random Forest Regressor;
* XGBoost Regressor;
* LSTM;
* GRU;
* Transformer for time series;
* survival analysis methods.

---

# 5. Vision Datasets

These datasets are used for visual inspection, defect classification, object detection, segmentation and industrial anomaly detection.

---

## 5.1 Manufacturing Quality Inspection

**Source:**
https://github.com/RajdeepBiswas/Manufacturing-Quality-Inspection

**Local path:**

```text
data/raw/vision/manufacturing_inspection/
```

**Description:**
This dataset contains front-view manufacturing images divided into OK and defective samples.

**Typical structure:**

```text
ok_front/
def_front/
```

**Use in S-Quality:**

* binary classification;
* first computer vision prototype;
* OK / Defect prediction;
* Streamlit demo;
* Grad-CAM explainability.

**Possible models:**

* CNN from scratch;
* ResNet50;
* EfficientNet;
* MobileNet;
* Vision Transformer.

---

## 5.2 NEU Surface Defect Database

**Source:**
https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database

**Local path:**

```text
data/raw/vision/neu_surface_defect/
```

**Description:**
NEU Surface Defect is a steel surface defect dataset containing several types of industrial surface defects.

**Classes:**

```text
Crazing
Inclusion
Patches
Pitted Surface
Rolled-in Scale
Scratches
```

**Use in S-Quality:**

* multi-class defect classification;
* steel surface inspection;
* object detection if XML annotations are available;
* defect localization;
* explainability.

**Possible models:**

* CNN;
* ResNet50;
* EfficientNet;
* YOLOv8;
* Faster R-CNN;
* Grad-CAM.

---

## 5.3 Kolektor Surface Defect Dataset

**Source:**
https://www.vicos.si/resources/kolektorsdd/

**Local path:**

```text
data/raw/vision/kolektorsdd/
```

**Description:**
KolektorSDD is an industrial surface defect dataset containing product images and pixel-level mask annotations.

**Typical structure:**

```text
kos01/
├── Part0.jpg
├── Part0_label.bmp
...
```

**Use in S-Quality:**

* defect segmentation;
* pixel-level defect detection;
* defect area calculation;
* severity scoring;
* mask-to-bounding-box conversion;
* root cause visual analysis.

**Possible models:**

* U-Net;
* SegFormer;
* DeepLabV3+;
* YOLOv8 segmentation;
* Mask R-CNN.

---

## 5.4 DAGM 2007 Dataset

**Source:**
https://www.kaggle.com/datasets/mhskjelvareid/dagm-2007-competition-dataset-optical-inspection

**Local path:**

```text
data/raw/vision/dagm2007/
```

**Description:**
DAGM 2007 is an optical inspection dataset containing 10 defect classes with training and test images and label masks.

**Typical structure:**

```text
Class1/
├── Train/
│   └── Label/
└── Test/
    └── Label/

Class2/
...
Class10/
```

**Use in S-Quality:**

* texture defect detection;
* segmentation;
* anomaly localization;
* synthetic defect analysis;
* model robustness testing.

**Possible models:**

* CNN;
* U-Net;
* Autoencoder;
* PatchCore;
* EfficientAD;
* anomaly segmentation models.

---

## 5.5 Magnetic Tile Defect Dataset

**Sources:**

* https://www.kaggle.com/datasets/alex000kim/magnetic-tile-surface-defects
* https://github.com/abin24/Magnetic-tile-defect-datasets.

**Local path:**

```text
data/raw/vision/magnetic_tile_defect/
```

**Classes:**

```text
MT_Blowhole
MT_Break
MT_Crack
MT_Fray
MT_Free
MT_Uneven
```

**Description:**
This dataset contains magnetic tile surface images with different defect categories and normal samples.

**Use in S-Quality:**

* magnetic surface inspection;
* multi-class defect classification;
* segmentation if masks are available;
* severity estimation;
* visual quality control.

**Possible models:**

* CNN;
* ResNet50;
* EfficientNet;
* YOLOv8;
* U-Net;
* Grad-CAM.

---

## 5.6 DeepPCB / PKU Market PCB Dataset

**Sources:**

* https://github.com/tangsanli5201/DeepPCB
* https://www.kaggle.com/datasets/arnablaha05/deep-pcb

**Local path:**

```text
data/raw/vision/pcb_defect/
├── deeppcb/
└── pku_market_pcb_enhanced/
```

**Description:**
DeepPCB and PKU Market PCB datasets contain printed circuit board images with common PCB defects.

**Typical defect types:**

```text
missing hole
mouse bite
open circuit
short
spur
spurious copper
pin hole
```

**Use in S-Quality:**

* PCB defect detection;
* industrial visual inspection;
* object detection;
* classification of defect types;
* quality inspection dashboard.

**Possible models:**

* YOLOv8;
* Faster R-CNN;
* SSD;
* RetinaNet;
* CNN;
* Mask R-CNN if masks are available.

---

## 5.7 MVTec AD Dataset

**Source:**
https://www.mvtec.com/research-teaching/datasets/mvtec-ad

**Local path:**

```text
data/raw/vision/mvtec_ad/
```

**Description:**
MVTec AD is a reference industrial anomaly detection dataset containing normal training images and defective test images for several object and texture categories.

**Typical categories:**

```text
bottle
cable
capsule
carpet
grid
hazelnut
leather
metal_nut
pill
screw
tile
toothbrush
transistor
wood
zipper
```

**Use in S-Quality:**

* anomaly detection;
* unknown defect detection;
* heatmap generation;
* defect localization;
* comparison between supervised and unsupervised inspection.

**Possible models:**

* Autoencoder;
* Variational Autoencoder;
* PatchCore;
* PaDiM;
* FastFlow;
* EfficientAD;
* Anomalib models.

---

## 5.8 Surface Crack Detection

**Source:**
https://www.kaggle.com/datasets/arunrk7/surface-crack-detection

**Local path:**

```text
data/raw/vision/surface_crack_detection/
```

**Typical structure:**

```text
Positive/
Negative/
```

**Description:**
This dataset contains images with and without cracks. It is useful for binary crack detection.

**Use in S-Quality:**

* crack detection;
* binary image classification;
* fast CNN prototype;
* explainability with Grad-CAM.

**Possible models:**

* CNN;
* ResNet50;
* MobileNet;
* EfficientNet;
* Vision Transformer.

---

# 6. Text / RAG Datasets

These datasets are used for the intelligent assistant, document search, incident analysis, recommendation generation and RAG pipelines.

---

## 6.1 Incident Management Dataset

**Sources:**

* https://www.kaggle.com/datasets/shamiulislamshifat/it-incident-log-dataset
* https://github.com/ARGULASAISURAJ/Incident_Management_Analysis

**Local path:**

```text
data/raw/text/incident_management/
```

**Main file:**

```text
incident_event_log.csv
```

**Description:**
This dataset contains incident logs that can be used to analyze incident categories, priorities, resolution times and support workflows.

**Use in S-Quality:**

* incident classification;
* priority prediction;
* search for similar incidents;
* recommendation of corrective actions;
* RAG assistant for quality events.

**Possible models:**

* TF-IDF + Logistic Regression;
* Sentence-BERT;
* KMeans clustering;
* Random Forest;
* RAG with vector database;
* LLM-based summarization.

---

## 6.2 Customer Support Tickets Dataset

**Source:**
https://www.kaggle.com/datasets/mirzayasirabdullah07/customer-support-tickets-dataset-200k-records

**Local path:**

```text
data/raw/text/customer_support_tickets/
```

**Description:**
This dataset contains customer support tickets. It is useful for classification, ticket routing, response generation and semantic search.

**Use in S-Quality:**

* ticket classification;
* automatic response recommendation;
* chatbot assistant;
* semantic search;
* similarity between historical tickets;
* quality issue tracking.

**Possible models:**

* TF-IDF;
* Logistic Regression;
* BERT;
* Sentence-BERT;
* clustering;
* RAG pipeline;
* LLM summarization.

---

## 6.3 NASA Lessons Learned

**Source:**
https://data.nasa.gov/dataset/nasa-engineering-network-lessons-learned

**Local path:**

```text
data/raw/text/nasa_lessons_learned/
```

**Description:**
NASA Lessons Learned contains technical lessons, recommendations and knowledge extracted from NASA engineering experience.

**Use in S-Quality:**

* knowledge base for RAG;
* recommendation generation;
* similar case retrieval;
* quality improvement assistant;
* PDCA and 5 Why support;
* root cause analysis.

**Possible models / tools:**

* text cleaning;
* embeddings;
* FAISS / ChromaDB;
* Sentence-BERT;
* RAG pipeline;
* LLM question-answering.

---

## 6.4 BuildingSMART IFC Samples

**Source:**
https://github.com/buildingSMART/Sample-Test-Files

**Local path:**

```text
data/raw/text/buildingsmart_ifc_samples/
```

**Important folders:**

```text
IFC 4.0.2.1/
IFC 4.3.2.0/
```

**Important files:**

```text
Building-Architecture.ifc
Building-Hvac.ifc
Building-Landscaping.ifc
Building-Structural.ifc
Infra-Bridge.ifc
Infra-Landscaping.ifc
Infra-Plumbing.ifc
Infra-Rail.ifc
Infra-Road.ifc
```

**Description:**
BuildingSMART IFC Samples contain BIM/IFC technical files. They are useful for testing technical document parsing and structured engineering data extraction.

**Use in S-Quality:**

* technical file parsing;
* RAG over engineering documents;
* extraction of structured information;
* chatbot for technical documents;
* quality assistant for industrial documentation.

**Possible tools:**

* IfcOpenShell;
* Python parsers;
* text extraction;
* embeddings;
* vector database;
* RAG pipeline.

---

# 7. Global Usage by S-Quality Module

## 7.1 Quality Control Module

Datasets used:

```text
SECOM
Welding Quality
SPC Monitoring
```

Main features:

* defect rate monitoring;
* process drift detection;
* statistical control charts;
* quality prediction;
* anomaly detection.

---

## 7.2 Predictive Maintenance Module

Datasets used:

```text
AI4I 2020
NASA CMAPSS
```

Main features:

* failure prediction;
* machine health score;
* Remaining Useful Life prediction;
* maintenance recommendation;
* risk dashboard.

---

## 7.3 Vision Inspection Module

Datasets used:

```text
Manufacturing Inspection
NEU Surface Defect
KolektorSDD
DAGM 2007
Magnetic Tile Defect
DeepPCB
PKU Market PCB
MVTec AD
Surface Crack Detection
```

Main features:

* OK / Defect classification;
* defect type classification;
* object detection;
* segmentation;
* anomaly detection;
* heatmap generation;
* visual explanation.

---

## 7.4 RAG / AI Assistant Module

Datasets used:

```text
Incident Management
Customer Support Tickets
NASA Lessons Learned
BuildingSMART IFC Samples
```

Main features:

* semantic search;
* similar case retrieval;
* automatic recommendation;
* QRQC generation;
* 5 Why analysis;
* PDCA support;
* chatbot assistant;
* document question answering.

---

# 8. Recommended Model Roadmap

## Phase 1 — Simple Baseline

```text
Quality:
- Logistic Regression
- Random Forest
- PCA

Vision:
- CNN
- ResNet50
- EfficientNet

Text:
- TF-IDF
- Sentence-BERT
```

## Phase 2 — Advanced AI

```text
Quality:
- XGBoost
- Isolation Forest
- Autoencoder

Vision:
- YOLOv8
- U-Net
- PatchCore
- EfficientAD

Text / RAG:
- ChromaDB or FAISS
- Sentence-BERT embeddings
- LLM-based QA
```

## Phase 3 — S-Quality Production Features

```text
- defect prediction;
- dynamic threshold alerts;
- visual defect detection;
- defect severity scoring;
- AI-generated QRQC;
- AI-generated 5 Why;
- AI-generated PDCA;
- automatic action plan;
- dashboard and reporting.
```

---

# 9. Dataset Inventory File

An automatic inventory was generated here:

```text
data/data_inventory.csv
```

The inventory contains:

```text
Category
DatasetName
Path
TotalFiles
CsvFiles
ImageFiles
AnnotationFiles
IfcFiles
```

This file is useful for:

* project documentation;
* dataset validation;
* README generation;
* preprocessing planning;
* report writing.

---

# 10. Final Dataset Status

```text
Quality / SPC
✅ SECOM
✅ Welding Quality
✅ SPC Monitoring

Maintenance
✅ AI4I 2020
✅ NASA CMAPSS

Vision
✅ Manufacturing Inspection
✅ NEU Surface Defect
✅ KolektorSDD
✅ DAGM 2007
✅ Magnetic Tile Defect
✅ DeepPCB / PKU Market PCB
✅ MVTec AD
✅ Surface Crack Detection

Text / RAG
✅ Incident Management
✅ Customer Support Tickets
✅ NASA Lessons Learned
✅ BuildingSMART IFC Samples
```

The dataset collection phase is complete.

Next steps:

```text
1. Clean duplicate folders.
2. Finalize data_inventory.csv.
3. Create preprocessing notebooks.
4. Build baseline models.
5. Prepare Streamlit dashboard.
6. Integrate RAG assistant.
```
