from pathlib import Path

PROJECT_ROOT = Path(".")

# ==========================
# DOSSIERS
# ==========================

directories = [
    # Data
    "data/raw/quality/secom",
    "data/raw/quality/welding_quality",
    "data/raw/quality/spc_monitoring",

    "data/raw/maintenance/ai4i2020",
    "data/raw/maintenance/nasa_cmapss",

    "data/raw/vision/manufacturing_inspection",
    "data/raw/vision/neu_surface_defect",
    "data/raw/vision/kolektorsdd",
    "data/raw/vision/dagm2007",
    "data/raw/vision/magnetic_tile_defect",

    "data/raw/vision/pcb_defect/deeppcb",
    "data/raw/vision/pcb_defect/pku_market_pcb",

    "data/raw/vision/mvtec_ad",
    "data/raw/vision/surface_crack_detection",

    "data/raw/text/incident_management",
    "data/raw/text/customer_support_tickets",
    "data/raw/text/nasa_lessons_learned",
    "data/raw/text/buildingsmart_ifc_samples",

    "data/processed",
    "data/features",
    "data/synthetic",

    # Notebooks
    "notebooks/phase1_quality",
    "notebooks/phase2_maintenance",
    "notebooks/phase3_vision_classification",
    "notebooks/phase4_vision_segmentation",
    "notebooks/phase5_nlp_rag",
    "notebooks/phase6_llm",

    # Models
    "models/quality",
    "models/maintenance",

    "models/vision/classification",
    "models/vision/segmentation",
    "models/vision/anomaly",

    "models/nlp/sentence_transformer",
    "models/nlp/chroma_db",
    "models/nlp/faiss_index",

    "models/llm/mistral_7b_quantized",

    # Backend
    "backend/api/routes",
    "backend/core",
    "backend/models",
    "backend/services",
    "backend/utils",

    # Frontend
    "frontend/src/components/Dashboard",
    "frontend/src/components/Charts",
    "frontend/src/components/QualityTools",
    "frontend/src/components/Alerts",
    "frontend/src/components/Vision",
    "frontend/src/components/Chatbot",

    "frontend/src/pages",
    "frontend/src/services",
    "frontend/src/utils",
    "frontend/public",

    # Monitoring
    "monitoring/prometheus",
    "monitoring/grafana",
    "monitoring/evidently",

    # Docker
    "docker",

    # Scripts
    "scripts",

    # Tests
    "tests/unit",
    "tests/integration",

    # Docs
    "docs",
]

# ==========================
# FICHIERS
# ==========================

files = [
    # Processed
    "data/processed/secom_clean.csv",
    "data/processed/ai4i_clean.csv",

    # Features
    "data/features/secom_features.pkl",
    "data/features/ai4i_features.pkl",

    # Notebooks phase 1
    "notebooks/phase1_quality/01_SECOM_RCA.ipynb",
    "notebooks/phase1_quality/02_SECOM_XGBoost_SHAP.ipynb",
    "notebooks/phase1_quality/03_Welding_Quality_SPC.ipynb",
    "notebooks/phase1_quality/04_SPC_Monitoring.ipynb",

    # Phase 2
    "notebooks/phase2_maintenance/01_AI4I_Predictive.ipynb",
    "notebooks/phase2_maintenance/02_NASA_CMAPSS_LSTM.ipynb",
    "notebooks/phase2_maintenance/03_NASA_CMAPSS_TimesNet.ipynb",

    # Phase 3
    "notebooks/phase3_vision_classification/01_Manufacturing_Inspection_CNN.ipynb",
    "notebooks/phase3_vision_classification/02_Surface_Crack_Detection.ipynb",
    "notebooks/phase3_vision_classification/03_NEU_Defect_Classification.ipynb",
    "notebooks/phase3_vision_classification/04_Transfer_Learning_ResNet.ipynb",

    # Phase 4
    "notebooks/phase4_vision_segmentation/01_KolektorSDD_Segmentation.ipynb",
    "notebooks/phase4_vision_segmentation/02_DeepPCB_YOLOv8.ipynb",
    "notebooks/phase4_vision_segmentation/03_MVTec_Anomaly_Detection.ipynb",
    "notebooks/phase4_vision_segmentation/04_PatchCore_EfficientAD.ipynb",

    # Phase 5
    "notebooks/phase5_nlp_rag/01_Incident_Classification.ipynb",
    "notebooks/phase5_nlp_rag/02_Embeddings_ChromaDB.ipynb",
    "notebooks/phase5_nlp_rag/03_Basic_RAG_Pipeline.ipynb",

    # Phase 6
    "notebooks/phase6_llm/01_Mistral_Local_Setup.ipynb",
    "notebooks/phase6_llm/02_Agentic_RAG.ipynb",
    "notebooks/phase6_llm/03_Fine_Tuning.ipynb",

    # Models
    "models/quality/secom_xgb.pkl",
    "models/quality/secom_scaler.pkl",
    "models/quality/secom_features.pkl",

    "models/maintenance/ai4i_xgb.pkl",
    "models/maintenance/cmapss_lstm.h5",
    "models/maintenance/cmapss_scaler.pkl",

    "models/vision/classification/casting_resnet50.h5",
    "models/vision/classification/crack_cnn.h5",
    "models/vision/classification/neu_efficientnet.h5",

    "models/vision/segmentation/kolektor_unet.h5",
    "models/vision/segmentation/deeppcb_yolov8.pt",

    "models/vision/anomaly/mvtec_patchcore.pkl",

    # Backend API
    "backend/api/routes/defects.py",
    "backend/api/routes/quality.py",
    "backend/api/routes/maintenance.py",
    "backend/api/routes/vision.py",
    "backend/api/routes/alerts.py",
    "backend/api/routes/reports.py",
    "backend/api/routes/qrqc.py",
    "backend/api/routes/fmea.py",
    "backend/api/routes/chatbot.py",
    "backend/api/routes/rag.py",

    "backend/api/websocket.py",
    "backend/api/main.py",

    # Core
    "backend/core/database.py",
    "backend/core/config.py",
    "backend/core/security.py",

    # Models
    "backend/models/defect.py",
    "backend/models/alert.py",
    "backend/models/qrqc.py",
    "backend/models/pdca.py",
    "backend/models/fmea.py",

    # Services
    "backend/services/classifier_service.py",
    "backend/services/predictor_service.py",
    "backend/services/vision_service.py",
    "backend/services/rag_service.py",
    "backend/services/alert_service.py",

    # Utils
    "backend/utils/logger.py",
    "backend/utils/validators.py",
    "backend/utils/helpers.py",

    # Docker
    "docker/Dockerfile.backend",
    "docker/Dockerfile.frontend",
    "docker/docker-compose.yml",

    # Scripts
    "scripts/download_datasets.py",
    "scripts/preprocess_all.py",
    "scripts/train_all_models.py",
    "scripts/deploy_models.py",

    # Docs
    "docs/user_guide.md",
    "docs/developer_guide.md",
    "docs/api_reference.md",
    "docs/model_cards.md",

    # Root
    "requirements.txt",
    "requirements-ml.txt",
    "requirements-dl.txt",
    ".env.example",
    ".gitignore",
    "Makefile",
    "README.md",
]

# ==========================
# CREATION
# ==========================

print(f"\nCréation de la structure : {PROJECT_ROOT}\n")

for directory in directories:
    path = PROJECT_ROOT / directory

    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)
        print(f"📁 Créé : {path}")

for file in files:
    path = PROJECT_ROOT / file

    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
        print(f"📄 Créé : {path}")

print("\n✅ Structure S-Quality prête.")