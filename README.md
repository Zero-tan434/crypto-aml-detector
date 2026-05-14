# 🔍 Crypto Transaction AML Detection System

A machine learning system that detects suspicious cryptocurrency transactions using a two-layer detection approach — combining supervised classification and unsupervised anomaly detection.

Built as a portfolio project simulating a real-world AML (Anti-Money Laundering) compliance monitoring system.

---

## 📌 Problem Statement

Cryptocurrency transactions are pseudonymous and high-volume, making manual AML review impractical. This system automates the detection of illicit transactions by analyzing behavioral patterns and network graph features — flagging high-risk wallets for compliance investigation.

---

## 🧠 How It Works

**Layer 1 — Isolation Forest (Unsupervised)**
- Detects behaviorally anomalous transactions without requiring labels
- Useful for catching novel fraud patterns not seen in training data

**Layer 2 — Random Forest Classifier (Supervised)**
- Trained on labeled illicit/licit transactions
- Captures known fraud patterns with high precision

**Risk Scoring Engine**
- Combines both model outputs into a unified risk score (0–1)
- Classifies each transaction as HIGH / MEDIUM / LOW risk
- Mimics real-world AML alert triage logic

---

## 📊 Model Performance

| Metric | Score |
|--------|-------|
| Overall Accuracy | 99% |
| Illicit Precision | 100% |
| Illicit Recall | 89% |
| Alert Precision | 100% |

---

## 🗂️ Dataset

**Elliptic Bitcoin Dataset** (via Kaggle)
- 203,769 Bitcoin transactions
- 166 transaction + graph features
- Labels: illicit (4,545) / licit (42,019) / unknown (157,205)
- Illicit sources include: dark markets, ransomware, Ponzi schemes, mixing services

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Streamlit
- Plotly
- Jupyter Notebook

---

## 📁 Project Structure