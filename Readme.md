# 🌱 Agrosense AI: Intelligent Fertilizer & Agronomy Recommendation System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Backend-Flask-green?style=flat-square&logo=flask)
![TailwindCSS](https://img.shields.io/badge/Frontend-TailwindCSS-06B6D4?style=flat-square&logo=tailwindcss)
![Machine Learning](https://img.shields.io/badge/ML-Scikit--Learn-orange?style=flat-square&logo=scikit-learn)
![LLM](https://img.shields.io/badge/AI-Google%20Gemini%201.5-8E44AD?style=flat-square&logo=google)

An end-to-end AgTech Decision Support Platform designed to optimize crop yield and soil health. **Agrosense AI** combines classical Machine Learning models with Large Language Models (LLM) to deliver site-specific fertilizer recommendations, soil amendment guidelines, and AI-driven agronomy consulting tailored for agricultural stakeholders and commercial farms.

---

## 📌 Executive Summary

Smallholder farmers and commercial farm managers often face sub-optimal crop yields due to improper fertilizer application, incorrect N-P-K (Nitrogen, Phosphorus, Potassium) ratios, and localized soil degradation. 

**Agrosense AI** addresses this challenge by providing an automated pipeline that:
1. Accepts soil test metrics ($N, P, K$, pH levels) and environmental conditions (temperature, humidity, soil moisture).
2. Runs parallel multi-model classification algorithms to predict precise fertilizer requirements.
3. Uses an integrated **Gemini AI Agronomy Agent** to translate raw model predictions into actionable, step-by-step farming advice and yield-optimization strategies.

---

## 🚀 Key Features

* **Dual-Engine Agronomy Framework:** Combines quantitative ML prediction algorithms with generative AI reasoning.
* **Multi-Model ML Evaluation:** Trains and compares multiple algorithms (*Random Forest, XGBoost, Decision Trees*) to select peak predictive accuracy.
* **Context-Aware Gemini AI Integration:** Synthesizes soil parameters into custom advisory notes, crop-rotation advice, and application timing schedules.
* **Modern Dashboard UI:** Built with Flask and Tailwind CSS for rapid, responsive web performance on desktop and mobile devices.
* **Automated Data Processing Pipeline:** Handles missing value imputation, outlier handling, and continuous parameter scaling for robust data handling.

---

## 🛠️ Tech Stack & Architecture

| Layer | Technologies & Tools |
| :--- | :--- |
| **Language & Core Logic** | Python 3.10+ |
| **Data Processing & ML** | Pandas, NumPy, Scikit-Learn, XGBoost, Joblib |
| **Generative AI** | Google Gemini API (`google-generativeai`), LangChain pattern concepts |
| **Web Backend** | Flask, RESTful Endpoints |
| **Frontend UI** | HTML5, JavaScript (Fetch API), Tailwind CSS |
| **Version Control & LFS** | Git, Git LFS (for dataset versioning), `.env` security protocols |

---

## 🏗️ System Architecture Flow

```text
[ Soil & Environmental Data ]
             │
             ▼
┌─────────────────────────┐
│ Data Preprocessing &    │ ◄── Scalers / Encoders
│ Feature Engineering     │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│ Machine Learning Engine │ ◄── Random Forest / XGBoost Models
│ (Fertilizer Prediction) │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Gemini AI Agent Engine │ ◄── Contextual Prompt Engineering
│ (Actionable Guidance)   │
└────────────┬────────────┘
             │
             ▼
[ Interactive Tailwind Dashboard ]