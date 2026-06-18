# Phase 5 – NLP, Semantic Search & Retrieval-Augmented Generation (RAG)

## Présentation

Cette phase introduit les technologies de traitement automatique du langage naturel (NLP) dans la plateforme S-Quality.

L'objectif est de transformer les connaissances qualité dispersées dans différents documents, incidents et retours d'expérience en une base de connaissances exploitable par l'intelligence artificielle.

Cette phase constitue la fondation de tous les futurs modules d'IA générative du projet :

- Agentic RAG
- Fine-Tuning Mistral
- Génération QRQC
- Génération 5Why
- Génération Ishikawa
- Chatbot Qualité

---

# Objectifs de la phase

Cette phase répond aux questions suivantes :

### Gestion des connaissances

- Comment capitaliser les retours d'expérience qualité ?
- Comment réutiliser les incidents passés ?

### Recherche intelligente

- Comment retrouver rapidement une information pertinente ?
- Comment effectuer une recherche sémantique plutôt qu'une simple recherche par mots-clés ?

### Assistance qualité

- Comment répondre automatiquement aux questions des ingénieurs qualité ?
- Comment exploiter les leçons apprises de la NASA pour améliorer les processus industriels ?

---

# Architecture globale

```text
Incidents qualité
NASA Lessons Learned
        │
        ▼
Classification NLP
        │
        ▼
Embeddings
        │
        ▼
ChromaDB
(Vector Database)
        │
        ▼
Retriever
        │
        ▼
RAG Pipeline
        │
        ▼
Réponses contextuelles
```

---

# Datasets utilisés

## Incident Management Dataset

Dataset contenant plusieurs milliers d'incidents.

Utilisé pour :

- Classification NLP
- Analyse des catégories
- Enrichissement des connaissances qualité

---

## NASA Lessons Learned

Base documentaire officielle NASA.

Contient :

- incidents historiques ;
- recommandations ;
- actions correctives ;
- retours d'expérience.

Utilisée comme base de connaissances qualité.

---

# Notebook 01 — Incident_Classification.ipynb

## Objectif

Classifier automatiquement les incidents qualité selon leur catégorie.

---

## Méthodologie

### Prétraitement NLP

- nettoyage du texte ;
- suppression des caractères inutiles ;
- normalisation.

### Vectorisation

- TF-IDF
- Représentations textuelles

### Classification

- modèles supervisés
- comparaison des performances

---

## Résultats générés

```text
incident_classification_results.csv
incident_model_comparison.csv
```

---

## Apport métier

Permet :

- l'automatisation du tri des incidents ;
- l'analyse des tendances ;
- la priorisation des actions qualité.

---

# Notebook 02 — Embeddings_ChromaDB.ipynb

## Objectif

Construire une base de connaissances vectorielle pour la recherche sémantique.

---

## Étapes réalisées

### Découpage documentaire

Les leçons NASA sont transformées en fragments de texte exploitables.

---

### Génération d'embeddings

Modèle utilisé :

```text
sentence-transformers/all-MiniLM-L6-v2
```

Chaque document est converti en vecteur sémantique.

---

### Stockage vectoriel

Base utilisée :

```text
ChromaDB
```

Contenant :

```text
2312 documents
```

---

## Résultats générés

```text
nasa_lessons_chunks.csv
semantic_search_test_results.csv
semantic_search_comparison.csv
```

---

## Fichiers modèles

```text
models/nlp/chromadb/
```

```text
models/nlp/faiss_index.pkl
models/nlp/sentence_bert_embeddings.pkl
```

---

## Apport métier

Permet :

- la recherche intelligente ;
- la récupération de leçons similaires ;
- la réutilisation du savoir qualité.

---

# Notebook 03 — Basic_RAG_Pipeline.ipynb

## Objectif

Construire un système Retrieval-Augmented Generation capable de répondre automatiquement aux questions qualité.

---

## Architecture

```text
Question utilisateur
        │
        ▼
Embedding
        │
        ▼
Retriever ChromaDB
        │
        ▼
Contexte pertinent
        │
        ▼
LLM
        │
        ▼
Réponse augmentée
```

---

## Composants

### Retriever

Recherche des documents les plus pertinents.

---

### Prompt Template

Construction dynamique du contexte.

---

### LLM

Modèle utilisé :

```text
FLAN-T5
```

ou modèle équivalent selon l'environnement d'exécution.

---

## Résultats générés

```text
rag_qa_pairs.csv
```

---

## Modèles générés

```text
rag_pipeline.pkl
rag_prompt_template.txt
```

---

## Rapport

```text
rag_pipeline_report.md
```

---

## Apport métier

Permet aux équipes qualité de :

- poser des questions en langage naturel ;
- obtenir des réponses contextualisées ;
- retrouver rapidement les recommandations pertinentes.

---

# Pipeline complet de la phase

```text
Incidents
     │
     ▼
Classification NLP
     │
     ▼
NASA Lessons
     │
     ▼
Embeddings
     │
     ▼
ChromaDB
     │
     ▼
Semantic Search
     │
     ▼
RAG Pipeline
     │
     ▼
Assistant Qualité
```

---

# Fichiers générés

## NLP

```text
incident_classification_results.csv
incident_model_comparison.csv
```

---

## Embeddings

```text
nasa_lessons_chunks.csv
semantic_search_test_results.csv
semantic_search_comparison.csv
```

---

## RAG

```text
rag_qa_pairs.csv
```

---

## Modèles

```text
models/nlp/chromadb/
models/nlp/faiss_index.pkl
models/nlp/sentence_bert_embeddings.pkl

models/nlp/rag_pipeline.pkl
models/nlp/rag_prompt_template.txt
```

---

# Technologies utilisées

## NLP

- NLTK
- Scikit-Learn
- Sentence Transformers

## Embeddings

- all-MiniLM-L6-v2

## Vector Databases

- ChromaDB
- FAISS

## LLM

- FLAN-T5
- Transformers

---

# Compétences démontrées

Cette phase démontre la maîtrise de :

- NLP industriel
- Classification de texte
- Semantic Search
- Embeddings
- Vector Databases
- Retrieval-Augmented Generation
- Knowledge Management
- Question Answering

---

# Contribution au projet S-Quality

Cette phase constitue la base de connaissances intelligente du projet.

Les résultats sont réutilisés directement dans :

- Agentic RAG
- Fine-Tuning Mistral
- QRQC Generation
- 5Why Generation
- Ishikawa Generation
- Chatbot Qualité

---

# Livrables S-Quality couverts

| ID | Livrable |
|------|------|
| 15 | Classification NLP des incidents |
| 16 | Embeddings & Base Vectorielle |
| 17 | Pipeline RAG |

---

# Conclusion

La Phase 5 transforme les connaissances qualité en une base de connaissances exploitable par l'IA.

Grâce aux embeddings, à ChromaDB et au RAG, elle permet de construire les premiers assistants qualité capables de raisonner à partir de documents réels et de fournir des réponses contextualisées aux utilisateurs.