# LeafCheck AI — Tomato Leaf Blight Screening System

AI-assisted web application that screens tomato leaf photographs for visible patterns associated with **Early Blight** and **Late Blight** using **TensorFlow/Keras MobileNetV2**, **Django**, and **SQLite**, with a **75% confidence gate** that flags ambiguous cases as **Uncertain** for expert review.

![LeafCheck AI Screening Dashboard](assets/screenshots/ui_dashboard.png)

## Problem Statement
Tomato growers who notice spots or discoloration on leaves may struggle to tell which plants need closer inspection. Different leaf conditions can look similar, and a grower managing many plants needs a consistent way to decide which cases to review first.

## Solution
**LeafCheck AI** screens uploaded tomato leaf photos for visible patterns associated with Early Blight, Late Blight, and Healthy foliage:
- **Confident Blight Detection (`>= 75%`):** Marks the plant as `Needs Inspection` so growers can prioritize immediate field review.
- **Uncertainty Gating (`< 75%`):** Flags ambiguous or low-confidence photos as `Uncertain` (`Expert Referral`) instead of guessing.
- **Healthy Leaf (`>= 75%`):** Marks the plant as `Cleared` for routine monitoring.
- **Prioritized Screening Queue:** Stores every scan with `Plant ID`, `Field Zone`, confidence score, and review status in SQLite, with real-time filtering on the dashboard.

## System Workflow
![LeafCheck AI Workflow](assets/charts/workflow_diagram.png)

## Model Evaluation
Evaluated on 450 held-out PlantVillage tomato leaf test images (150 per class) with a 75% confidence threshold:
- **Confident-Set Accuracy:** `94.8%`
- **Macro F1-Score:** `94.7%`
- **Uncertainty Referral Rate:** `6.7%` (`30 / 450`)
- **Average CPU Inference Latency:** `0.24 s / image`

![LeafCheck AI Evaluation Metrics](assets/charts/evaluation_metrics.png)

## Project Structure
```text
LeafCheck-AI/
├── manage.py
├── requirements.txt
├── leafcheck_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── leafcheck/
│   ├── models.py          # LeafScan SQLite model
│   ├── ml_model.py        # MobileNetV2 preprocessing, inference & 75% uncertainty gate
│   ├── views.py           # Auth views, dashboard, /api/scan/ & /api/scans/
│   ├── urls.py
│   ├── admin.py
│   └── templates/
│       ├── dashboard.html
│       ├── login.html
│       └── register.html
├── assets/
│   ├── charts/            # Workflow & evaluation diagrams
│   └── screenshots/       # UI & database table previews
└── LeafCheck_AI_Project_Logbook.pdf
```

## Quick Start
```bash
# 1. Clone the repository
git clone https://github.com/rinshidvp/LeafCheck-AI.git
cd LeafCheck-AI

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py migrate

# 4. Run the development server
python manage.py runserver
```

> **Model Weights:** Place your trained MobileNetV2 weights at `leafcheck/weights/leafcheck_mobilenetv2.keras` before running live leaf inference.

## Documentation
- **CBSE AI Project Logbook (PDF):** `LeafCheck_AI_Project_Logbook.pdf`
- **Editable Word Logbook (DOCX):** `LeafCheck_AI_Project_Logbook.docx`
