# Fraud Detection Pipeline

A machine learning–based fraud detection pipeline that analyzes credit card transactions using a combination of predictive modeling and rule-based risk scoring. The project simulates real-world fraud detection workflows used by payment networks and financial institutions to identify suspicious transactions while minimizing false positives.

---

# Features

* Processed **284,807** credit card transactions
* Machine learning–based fraud detection using Random Forest
* Rule-based risk scoring system
* Fraud alert generation
* Suspicious user profiling
* Automated CSV and PDF report generation
* Data preprocessing and feature engineering
* End-to-end fraud analysis pipeline

---

# Tech Stack

## Languages

* Python

## Libraries

* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* NetworkX
* Joblib

---

# Project Workflow

1. Data preprocessing and cleaning
2. Feature engineering
3. Machine learning model training
4. Fraud prediction
5. Rule-based risk scoring
6. Suspicious user identification
7. Fraud alert generation
8. CSV/PDF report generation

---

# Machine Learning Model

**Algorithm**

* Random Forest Classifier

**Performance**

| Metric    | Value |
| --------- | ----- |
| Precision | 96%   |
| ROC-AUC   | 0.953 |

The model prioritizes reducing false positives while maintaining high fraud detection accuracy.

---

# Risk Analysis

The system performs multi-layer fraud analysis by combining machine learning predictions with business rules.

Implemented checks include:

* High-value transaction detection
* Suspicious transaction frequency
* Unusual transaction timing
* Combined fraud risk scoring

These checks are aggregated into a four-layer risk scoring mechanism that prioritizes transactions requiring manual review.

---

# Reports Generated

The pipeline automatically generates:

* Fraud Alerts
* Suspicious User Reports
* Transaction Risk Reports
* CSV Outputs
* PDF Summary Reports

---

# Project Structure

```
Fraud-Detection-Pipeline/
│
├── data/
├── models/
├── outputs/
├── scripts/
├── notebooks/
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Fraud-Detection-Pipeline.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the complete pipeline

```bash
python full_pipeline.py
```

---

# Dataset

The project uses the publicly available **Credit Card Fraud Detection Dataset** containing **284,807** anonymized credit card transactions.

---

# Key Highlights

* Processed over **284K** transactions
* Achieved **96% Precision**
* Achieved **0.953 ROC-AUC**
* Implemented four-layer risk scoring
* Automated fraud alert generation
* End-to-end fraud detection workflow
* Modular and reusable pipeline architecture

---

# Future Improvements

* Real-time fraud detection using streaming data
* Explainable AI with SHAP/LIME
* REST API deployment
* Interactive monitoring dashboard
* Docker containerization
* Cloud deployment (AWS/GCP/Azure)

---

# Author

**Ayushi Tripathi**

GitHub: https://github.com/Ayushitripathi110505
