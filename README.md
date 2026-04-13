# 🛡️ AI-Powered Cybersecurity Threat Detection System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white"/>
  <img src="https://img.shields.io/badge/Dataset-KDD%20Cup%201999-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Models-Random%20Forest%20%7C%20Isolation%20Forest-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-red?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Complete-success?style=for-the-badge"/>
</p>

<p align="center">
  <b>An end-to-end AI system that detects cyber threats in network traffic using Machine Learning.</b><br/>
  Trained on 494,021 real network connection records — detects DoS, Probe, R2L, U2R attacks.
</p>

---

## 📌 Table of Contents
- [Project Overview](#-project-overview)
- [Problem Statement](#-problem-statement)
- [Industry Relevance](#-industry-relevance)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [Project Structure](#-project-structure)
- [Dataset](#-dataset)
- [Installation](#-installation)
- [How to Run](#-how-to-run)
- [Results](#-results)
- [Output Graphs](#-output-graphs)
- [Learning Outcomes](#-learning-outcomes)
- [Interview Q&A](#-interview-qa)

---

## 🔍 Project Overview

This project builds a complete **AI-powered cybersecurity threat detection system** that:

- Loads and preprocesses **494,021 network traffic records**
- Automatically selects the **top 20 most important features**
- Trains **3 ML models** — Random Forest, Logistic Regression, Isolation Forest
- Detects **23 types of cyberattacks** including DoS, SMURF, NEPTUNE, PORTSWEEP
- Generates a **real-time threat report** with HIGH THREAT and ATTACK classification
- Produces **6 professional visualization graphs**
- Saves trained models for future deployment

---

## 🚨 Problem Statement

Traditional firewalls and rule-based intrusion detection systems (IDS) rely on
manually written static rules. These systems:

- ❌ Cannot detect **new/unknown attack patterns**
- ❌ Generate **too many false positives**
- ❌ Cannot **scale** to modern high-speed networks
- ❌ Require **constant manual updates**

**Solution:** Use Machine Learning to automatically learn normal vs malicious
behavior from historical data, enabling dynamic detection of novel threats.

---

## 🏢 Industry Relevance

Companies like **IBM Security, Palo Alto Networks, CrowdStrike, Darktrace,
and Cisco** use similar AI-based systems for:

| Use Case | Description |
|----------|-------------|
| Network Intrusion Detection | Detect unauthorized access attempts |
| SOC Automation | Auto-classify and prioritize alerts |
| Anomaly Detection | Find unusual behavior in real time |
| Threat Intelligence | Identify attack patterns and sources |
| Fraud Detection | Flag suspicious financial transactions |

This project simulates exactly how a **Security Operations Center (SOC)**
analyst would build an automated threat detection pipeline.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python 3.10+ | Core programming language |
| Pandas | Data loading and manipulation |
| NumPy | Numerical computations |
| Scikit-learn | ML model training and evaluation |
| Matplotlib | Graph and chart generation |
| Seaborn | Statistical visualizations |
| Joblib | Model saving and loading |
| Random Forest | Supervised attack classification |
| Isolation Forest | Unsupervised anomaly detection |
| Logistic Regression | Binary threat classification |

---

## 🏗️ Project Architecture
Raw Network Logs (KDD Cup Dataset)
│
▼
┌─────────────────────┐
│   Data Loading       │  ← load_data.py
│   494,021 records    │
└────────┬────────────┘
│
▼
┌─────────────────────┐
│   Preprocessing      │  ← preprocess.py
│   Clean, Encode,     │
│   Scale Features     │
└────────┬────────────┘
│
▼
┌─────────────────────┐
│  Feature Engineering │  ← feature_engineering.py
│  Top 20 Features     │
│  (RF Importance)     │
└────────┬────────────┘
│
┌────┴────┬──────────────┐
▼         ▼              ▼
┌────────┐ ┌──────────┐ ┌──────────────┐
│Random  │ │Logistic  │ │  Isolation   │
│Forest  │ │Regression│ │  Forest      │
│(Class.)│ │(Binary)  │ │  (Anomaly)   │
└────┬───┘ └────┬─────┘ └──────┬───────┘
└──────────┴──────────────┘
│
▼
┌─────────────────────────┐
│   Prediction Engine      │  ← threat_detection.py
│   NORMAL / ATTACK /      │
│   HIGH THREAT            │
└──────────┬──────────────┘
│
┌────┴────┐
▼         ▼
┌──────────┐ ┌────────────┐
│  Alerts  │ │  Graphs    │  ← visualize.py
│  Report  │ │  (6 plots) │
│  CSV     │ │            │
└──────────┘ └────────────┘

---

## 📁 Project Structure
AI-Cybersecurity-Threat-Detection/
│
├── data/
│   ├── kddcup.data_10_percent.csv     # Raw KDD dataset
│   └── network_data.csv               # Processed dataset
│
├── src/
│   ├── load_data.py                   # Dataset loading
│   ├── preprocess.py                  # Data cleaning & encoding
│   ├── feature_engineering.py         # Feature selection
│   ├── train_model.py                 # Model training
│   ├── evaluate.py                    # Metrics & confusion matrix
│   ├── threat_detection.py            # Alert generation
│   ├── visualize.py                   # All graphs
│   └── convert_kdd.py                 # Dataset converter
│
├── models/
│   ├── random_forest.pkl              # Saved RF model
│   ├── logistic_regression.pkl        # Saved LR model
│   └── isolation_forest.pkl           # Saved IF model
│
├── images/
│   ├── attack_distribution.png        # Traffic pie + bar chart
│   ├── attack_types.png               # All attack types
│   ├── anomaly_scores.png             # Isolation Forest scatter
│   ├── confusion_matrix.png           # RF confusion matrix
│   ├── model_comparison.png           # Accuracy comparison
│   ├── threat_timeline.png            # Timeline of detections
│   └── feature_importance.png         # Top 15 features
│
├── outputs/
│   └── threat_report.csv              # Full threat detection report
│
├── docs/
├── notebooks/
├── main.py                            # Master pipeline
├── requirements.txt
├── .gitignore
└── README.md

---

## 📊 Dataset

| Property | Details |
|----------|---------|
| Name | KDD Cup 1999 Dataset |
| Source | UCI Machine Learning Repository |
| Records | 494,021 network connections |
| Features | 41 network traffic features |
| Labels | 23 attack types + Normal |
| Size | ~75 MB |

**Attack Categories:**

| Category | Examples |
|----------|---------|
| DoS | SMURF, NEPTUNE, BACK, TEARDROP, POD |
| Probe | PORTSWEEP, IPSWEEP, NMAP, SATAN |
| R2L | WAREZCLIENT, GUESS_PASSWD, FTP_WRITE |
| U2R | BUFFER_OVERFLOW, ROOTKIT, LOADMODULE |

---

## ⚙️ Installation

**Step 1 — Clone the repository:**
```bash
git clone https://github.com/YOUR_USERNAME/AI-Cybersecurity-Threat-Detection.git
cd AI-Cybersecurity-Threat-Detection
```

**Step 2 — Create virtual environment:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**Step 3 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 4 — Download dataset:**

Download KDD Cup dataset from [UCI Repository](https://kdd.ics.uci.edu/databases/kddcup99/kddcup99.html)
and place `kddcup.data_10_percent` in the `data/` folder, then run:
```bash
python src/convert_kdd.py
```

---

## ▶️ How to Run

```bash
python main.py
```

**Expected output:**
<img width="1475" height="919" alt="image" src="https://github.com/user-attachments/assets/399cabe3-6f13-4765-88cd-54e774abf595" />

