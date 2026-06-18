# Phase 6 – Large Language Models, Agentic AI & Quality Knowledge Generation

## Présentation

Cette phase constitue le module d'intelligence artificielle générative de la plateforme S-Quality.

L'objectif est de transformer l'ensemble des connaissances produites dans les phases précédentes en un assistant qualité intelligent capable de :

- répondre aux questions qualité ;
- rechercher automatiquement dans les bases documentaires ;
- générer des analyses 5 Why ;
- générer des diagrammes d'Ishikawa ;
- générer des rapports QRQC ;
- valider la cohérence des analyses ;
- synthétiser vocalement les rapports ;
- interagir avec les utilisateurs via une interface conversationnelle.

Cette phase combine :

- Retrieval-Augmented Generation (RAG)
- Agentic AI
- Fine-Tuning LoRA
- Large Language Models
- Quality Knowledge Management
- Conversational AI

---

# Vision globale

Le module LLM de S-Quality agit comme un ingénieur qualité virtuel.

```text
Question utilisateur
          │
          ▼
Agent IA
          │
          ▼
RAG + ChromaDB
          │
          ▼
NASA Lessons
Incidents
QRQC
5Why
Ishikawa
          │
          ▼
LLM Fine-Tuned
          │
          ▼
Réponse Qualité
```

---

# Sources de connaissances utilisées

Les modèles s'appuient sur :

## Phase 1

- RCA
- Causes racines
- SPC

---

## Phase 2

- Maintenance prédictive
- RUL
- Forecasting

---

## Phase 3

- Classification visuelle

---

## Phase 4

- Anomaly Detection
- Segmentation
- Vision IA avancée

---

## Phase 5

- NASA Lessons Learned
- ChromaDB
- RAG
- Classification incidents

---

# Architecture générale

```text
                     ┌─────────────┐
                     │ Utilisateur │
                     └──────┬──────┘
                            │
                            ▼
                    ┌───────────────┐
                    │ Chatbot S-Quality │
                    └──────┬────────┘
                           │
             ┌─────────────┴─────────────┐
             │                           │
             ▼                           ▼
       Agentic RAG                  LLM Fine-Tuned
             │                           │
             ▼                           ▼
        ChromaDB                 Mistral / Llama
             │
             ▼
      NASA Lessons
```

---

# Notebook 01 — Mistral_Local_Setup.ipynb

## Objectif

Déployer un modèle Mistral localement.

---

## Fonctionnalités

- chargement du modèle quantifié ;
- configuration API locale ;
- génération de texte ;
- tests qualité.

---

## Livrables

```text
models/llm/mistral_api.py
models/llm/mistral_config.json
```

---

# Notebook 02 — Agentic_RAG.ipynb

## Objectif

Créer un agent capable de raisonner et d'utiliser des outils.

---

## Outils développés

### Recherche documentaire

```text
search_quality_knowledge()
```

---

### FMEA

```text
fmea_analysis()
```

---

### Pareto

```text
pareto_analysis()
```

---

### Calculateur

```text
calculate()
```

---

## Livrables

```text
agentic_rag_agent.pkl
agentic_tools.py
agentic_qa_pairs.csv
```

---

# Notebook 03 — Fine_Tuning.ipynb

## Objectif

Adapter Mistral au vocabulaire qualité.

---

## Dataset

```text
1529 exemples qualité
```

Sources :

- NASA
- Incidents
- QRQC
- 5 Why
- RCA
- Agentic RAG

---

## Technique

```text
LoRA
r=16
alpha=32
```

---

## Livrables

```text
mistral_finetuned/
lora_adapter.pkl
finetune_dataset.csv
```

---

# Notebook 04 — 5Why_Generation.ipynb

## Objectif

Générer automatiquement des analyses 5 Why.

---

## Modes

### Template

Analyse déterministe.

### LLM

Analyse générée par Mistral Fine-Tuned.

### Validation

Score automatique de qualité.

---

## Résultats

```text
88 analyses générées
Score moyen ≈ 0.98
```

---

## Livrables

```text
5why_generated.csv
5why_prompt_template.txt
```

---

# Notebook 05 — Ishikawa_Generation.ipynb

## Objectif

Créer automatiquement des diagrammes Ishikawa.

---

## Catégories

```text
Machine
Method
Material
Manpower
Measurement
Environment
```

---

## Résultats

```text
98 diagrammes générés
```

---

## Livrables

```text
ishikawa_generated.csv
ishikawa_prompt_template.txt
```

---

# Notebook 06 — QRQC_Generation.ipynb

## Objectif

Générer automatiquement des rapports QRQC.

---

## Sources utilisées

- 5 Why
- Ishikawa
- Incidents
- Causes racines

---

## Résultats

```text
65 QRQC générés
Score qualité ≈ 0.97
```

---

## Livrables

```text
qrqc_generated.csv
qrqc_prompt_template.txt
```

---

# Notebook 07 — Llama_FineTune.ipynb

## Objectif

Comparer Mistral et Llama.

---

## Modèle

```text
Llama 3.2 3B Instruct
```

---

## Technique

```text
LoRA
```

---

## Livrables

```text
llama_finetuned/
llama_lora_adapter.pkl
llama_vs_mistral_comparison.csv
```

---

# Notebook 08 — QRQC_AutoCorrect.ipynb

## Objectif

Valider et corriger automatiquement les QRQC.

---

## Vérifications

- sections obligatoires ;
- cohérence ;
- complétude ;
- répétitions.

---

## Résultats

```text
Score initial : 0.969
Score final : 0.996
100% QRQC valides
```

---

## Livrables

```text
qrqc_corrected.csv
qrqc_validation_scores.csv
qrqc_validator.pkl
```

---

# Notebook 09 — Text_to_Speech.ipynb

## Objectif

Transformer les rapports qualité en synthèse vocale.

---

## Langues supportées

- Français
- Anglais
- Arabe

---

## Cas d'usage

- réunions qualité ;
- accessibilité ;
- reporting vocal.

---

## Livrables

```text
report_summary.txt
report_audio.mp3
tts_config.pkl
```

---

# Notebook 10 — Chatbot_Integration.ipynb

## Objectif

Créer l'assistant conversationnel final S-Quality.

---

## Fonctionnalités

### Mémoire conversationnelle

```text
BufferMemory
```

---

### Recherche documentaire

```text
ChromaDB
```

---

### Réponses contextuelles

```text
Agentic RAG
```

---

### Historisation

```text
chatbot_history.csv
```

---

## Livrables

```text
chatbot_memory.pkl
chatbot_config.json
chatbot_history.csv
```

---

# Comparaison Mistral vs Llama

| Critère | Mistral 7B | Llama 3.2 3B |
|----------|------------|------------|
| Taille | Plus grand | Plus léger |
| Vitesse | Moyenne | Rapide |
| QRQC | Excellent | Très bon |
| 5 Why | Excellent | Très bon |
| RAG | Excellent | Bon |
| Mémoire | Plus élevée | Plus faible |

Dans ce projet, Mistral Fine-Tuned constitue le modèle principal retenu.

---

# Livrables principaux

```text
mistral_finetuned/
llama_finetuned/

agentic_rag_agent.pkl

5why_generated.csv
ishikawa_generated.csv
qrqc_generated.csv
qrqc_corrected.csv

chatbot_history.csv

report_audio.mp3
```

---

# Technologies utilisées

## LLM

- Mistral 7B
- Llama 3.2

---

## Fine-Tuning

- LoRA
- PEFT

---

## NLP

- Transformers
- Sentence Transformers

---

## Vector Database

- ChromaDB

---

## Agentic AI

- ReAct Pattern
- Tool Calling

---

## Audio

- gTTS
- Coqui TTS

---

# Compétences démontrées

Cette phase démontre la maîtrise de :

- Large Language Models
- Fine-Tuning LoRA
- Agentic AI
- Retrieval-Augmented Generation
- Knowledge Management
- Conversational AI
- Quality Engineering Automation
- AI-Powered Decision Support

---

# Contribution au projet S-Quality

Cette phase constitue le cerveau du système.

Elle fédère les connaissances issues des phases précédentes afin de fournir :

- un assistant qualité intelligent ;
- une génération automatique de documents qualité ;
- une aide à la décision basée sur l'IA ;
- une interface conversationnelle exploitable par les équipes industrielles.

---

# Conclusion

La Phase 6 représente l'aboutissement du projet S-Quality.

Elle combine modèles de langage, bases de connaissances, raisonnement agentique et génération documentaire afin de créer un véritable copilote qualité capable d'assister les ingénieurs dans leurs activités quotidiennes.