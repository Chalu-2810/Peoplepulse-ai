# 🚀 PeoplePulse AI

### 🧠 Enterprise Workforce Intelligence & Predictive People Analytics

PeoplePulse AI is an end-to-end HR analytics project that combines workforce data engineering, SQL analytics, predictive attrition modeling, business intelligence architecture, and an interactive Streamlit application.

The project demonstrates how employee data can be transformed into workforce metrics, explainable attrition risk scores, and interactive analytical workflows.

> ⚠️ **Note:** This is a portfolio project built with synthetic employee data. Predictive results are illustrative and are not validated on real-world employee outcomes.

---

## 📑 Table of Contents

- [📌 Project Overview](#-project-overview)
- [✨ Key Features](#-key-features)
- [🏗️ Architecture](#️-architecture)
- [🛠️ Technology Stack](#️-technology-stack)
- [📊 Reported Results](#-reported-results)
- [📂 Repository Structure](#-repository-structure)
- [⚙️ Getting Started](#️-getting-started)
- [🤖 Machine Learning Workflow](#-machine-learning-workflow)
- [🧪 Testing](#-testing)
- [⚠️ Limitations & Responsible Use](#️-limitations--responsible-use)
- [🔮 Future Improvements](#-future-improvements)
- [📜 License](#-license)
- [👨‍💻 Author](#-author)

---

## 📌 Project Overview

PeoplePulse AI explores how an integrated analytics platform can help HR teams investigate workforce composition, attrition, compensation, recruitment, performance, and diversity.

Rather than building an isolated dashboard or notebook, the project connects data generation, analytical modeling, machine learning, visualization architecture, and application development in one repository.

### 🎯 Project Objectives

- 📊 Analyze workforce composition and employee trends.
- 🔍 Identify attrition patterns and retention-related insights.
- 🤖 Develop predictive employee attrition models.
- 🧠 Explain model predictions using feature importance and SHAP.
- 📈 Establish workforce KPIs and a business intelligence reporting framework.
- 💻 Deliver insights through an interactive Streamlit application.
- 🧪 Validate data, metrics, and model behavior through automated tests.

---

## ✨ Key Features

### 👥 Workforce Analytics

- 📊 Executive workforce overview and departmental analysis.
- 📉 Attrition intelligence and retention-related metrics.
- 💰 Compensation and salary analytics.
- 🎯 Recruitment and hiring analytics.
- 🏆 Performance and training analytics.
- 🌍 Workforce diversity analytics.
- 🔎 Employee search and administrative workflows.

### 🤖 Predictive Analytics

- 📌 Employee attrition classification and risk scoring.
- ⚖️ Comparison of classification approaches.
- 🚦 Risk segmentation based on predicted probabilities.
- 🔬 Feature importance analysis.
- 🧠 SHAP-based model explanations.
- 💾 Saved model and preprocessing artifacts for inference.

### 🗄️ Data Engineering & SQL

- 🧾 Synthetic workforce dataset containing 10,000 employee records and 24 attributes.
- 🐘 PostgreSQL and MySQL schemas, plus SQL Server resources.
- 🏗️ Dimensional modeling and analytical SQL libraries.
- 🔄 Data loading and transformation resources.
- ✅ Data validation queries and automated data-quality tests.

### 📈 Business Intelligence

- 🎯 Workforce KPI framework.
- 📊 Power BI architecture and reporting specifications.
- 🧮 DAX measure library.
- 📋 Executive and operational reporting concepts.
- 🧪 Dashboard validation resources.

### 💻 Application & Deployment

- 🖥️ Multi-page Streamlit application.
- 🔐 Authentication and role-based access control.
- 📤 Reporting and data export utilities.
- 🛠️ Reusable application components.
- 🐳 Docker and Docker Compose configuration.
- 📚 Setup and deployment documentation.

---

## 🏗️ Architecture

PeoplePulse AI connects data preparation, analytical modeling, predictive analytics, and application development into a unified workflow.

```text
                 🧾 Synthetic HR Dataset
                          |
                          v
               🔍 Data Profiling & Validation
                          |
                          v
             🗄️ SQL Schemas & Data Modeling
                          |
                 +--------+--------+
                 |                 |
                 v                 v
           📊 Workforce KPIs    🤖 ML Training
           & DAX Resources     & Evaluation
                 |                 |
                 |                 v
                 |          🚦 Employee Risk Scores
                 |          🧠 SHAP Explanations
                 |                 |
                 +--------+--------+
                          |
                          v
                💻 Streamlit Application
                          |
                          v
             📈 Workforce Insights & Reporting
```

### 🔄 End-to-End Workflow

1. 🧾 Generate and prepare synthetic employee data.
2. 🔍 Profile data and validate data quality.
3. 🗄️ Structure data using SQL schemas and analytical models.
4. 📊 Define workforce KPIs and reporting metrics.
5. 🤖 Train and evaluate attrition classification models.
6. 🚦 Generate employee risk scores and risk segments.
7. 🧠 Interpret model behavior using SHAP.
8. 💻 Present workforce analytics through Streamlit.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| 🐍 Programming | Python |
| 📊 Data Analysis | Pandas, NumPy |
| 🗄️ Databases | SQL, PostgreSQL, MySQL, SQL Server resources |
| 🤖 Machine Learning | scikit-learn, XGBoost |
| 🧠 Explainability | SHAP |
| 📈 Business Intelligence | Power BI, DAX |
| 💻 Application | Streamlit |
| 🧪 Testing | pytest |
| 🐳 Deployment | Docker, Docker Compose |
| 📓 Exploration | Jupyter Notebook |

---

## 📊 Reported Results

The project documentation reports the following results:

| Metric | Reported Value |
|---|---:|
| 👥 Synthetic employee records | 10,000 |
| 🧾 Dataset attributes | 24 |
| 📉 Baseline attrition rate | 23.8% |
| 🎯 Precision lift at the top-risk decile | 1.62× |
| 🚦 Attrition-rate difference between lowest- and highest-risk tiers | 3.4× |
| 📊 Documented workforce KPIs | 52 |
| 🧪 Automated tests reported in the README | 77 |

> 📌 **Important:** These are project-reported results, not independently verified benchmarks. Reproduce the model evaluation and test suite before treating the figures as verified. Because the dataset is synthetic, these results do not establish predictive performance on real employee populations.

---

## 📂 Repository Structure

```text
PeoplePulseAI/
│
├── 📁 data/
│   ├── PeoplePulse_HR_Dataset.csv
│   ├── generate_hr_dataset.py
│   └── dataset_profile.html
│
├── 📁 sql/
│   ├── postgresql_schema.sql
│   ├── mysql_schema.sql
│   ├── 01_ddl_and_rls.sql
│   ├── 02_dbt_models.sql
│   ├── 03_sql_library.sql
│   └── 📁 validation/
│
├── 📁 ml_models/
│   ├── train_attrition_model.py
│   ├── score_employees.py
│   ├── features.py
│   ├── model_comparison.csv
│   ├── feature_importance.csv
│   └── 📁 artifacts/
│
├── 📁 powerbi/
│   └── dax_measures_phase4.dax
│
├── 📁 notebooks/
│   └── 01_exploratory_analysis.ipynb
│
├── 📁 streamlit_app/
│   ├── Home.py
│   ├── 📁 pages/
│   ├── 📁 utils/
│   └── DEPLOYMENT.md
│
├── 📁 tests/
├── 📁 deployment/
│   └── 📁 docker/
├── 📁 docs/
├── requirements.txt
└── README.md
```

---

## ⚙️ Getting Started

Follow these steps to set up the project locally.

### 1️⃣ Clone the Repository

Replace `YOUR_USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR_USERNAME/peoplepulse-ai.git
cd peoplepulse-ai
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**🪟 Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**🐧 macOS / Linux**

```bash
source .venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

📌 Copy `.env.example` to `.env` if that file is included in your repository, then configure the required environment variables.

```text
.env.example → .env
```

🔐 Never commit passwords, API keys, database credentials, or other secrets to GitHub.

### 5️⃣ Launch the Streamlit Application

```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run Home.py
```

🌐 Open the local URL displayed in your terminal by Streamlit.

📚 For database setup, model training, testing, and deployment, consult the relevant documentation included in the repository.

> 🔐 Before exposing the application to other users, replace default credentials and verify authentication, authorization, and security settings.

---

## 🤖 Machine Learning Workflow

The predictive analytics workflow demonstrates how employee data can be used to explore attrition risk.

### 🔬 Workflow Steps

1. 🧾 Prepare and inspect the synthetic workforce dataset.
2. 🛠️ Engineer and validate model features.
3. 🌳 Train and compare classification models.
4. 📊 Evaluate classification and risk-ranking performance.
5. 🔮 Generate employee-level attrition predictions.
6. 🚦 Assign risk tiers and inspect outcome distributions.
7. 🧠 Use feature importance and SHAP to interpret model behavior.
8. 💾 Save model artifacts and use the scoring workflow for inference.

### 🎯 Analytical Objective

The objective is to explore whether a model can rank employees by their predicted attrition risk and help analysts investigate the factors influencing those predictions.

⚠️ The resulting scores are experimental decision-support outputs. They should not be interpreted as certain predictions of individual employee behavior.

---

## 🧪 Testing

The repository includes automated tests covering areas such as:

- ✅ Data quality validation.
- 📊 KPI calculation validation.
- 🤖 Model validation.
- 🔄 Feature consistency.
- 📈 Dashboard validation.

### ▶️ Run Tests

From the repository root, execute:

```bash
pytest tests/ -v
```

📌 Use the actual output from your environment to report the number of passing tests. The documented test count should not be confused with a currently verified passing-test count.

---

## ⚠️ Limitations & Responsible Use

- 🧾 **Synthetic data:** The employee dataset does not represent actual employees.
- 📊 **Model validity:** Predictive performance depends on the assumptions and patterns built into the generated data.
- 🧠 **Explainability:** SHAP explains model behavior but does not establish causation.
- ⚖️ **Fairness:** Subgroup performance and potential bias require further evaluation.
- 🔐 **Privacy:** Real-world use would require appropriate privacy protections and access controls.
- 👥 **Human oversight:** Predictions should not be used as the sole basis for employment decisions.
- 🎯 **External validity:** Real-world deployment would require independent validation, calibration, and ongoing monitoring.

---

## 🔮 Future Improvements

- 🌐 Evaluate the workflow using appropriately governed real-world or external benchmark data.
- ⏳ Add temporal validation and probability calibration.
- ⚖️ Expand fairness and subgroup performance assessments.
- 📊 Publish a finished Power BI report and dashboard screenshots.
- 🔄 Introduce continuous integration and reproducible deployment checks.
- 🔗 Integrate approved HR information systems with privacy and access controls.
- 📈 Add model monitoring, drift detection, and performance tracking.
- 🧪 Expand integration and end-to-end application tests.

---

## 📜 License

The project documentation identifies the project as MIT-licensed.

Please verify that the repository contains the appropriate `LICENSE` file and that its terms match the published code before distributing the project.

---

## 👨‍💻 Author

**YOUR NAME**

- 💼 LinkedIn: https://www.linkedin.com/in/chalukya-b-38313b2a1/
- 🌐 Portfolio: https://chalu-2810.github.io/PORTFOLIO/
- 🐙 GitHub: https://github.com/Chalu-2810

---

⭐ **If you find this project useful, consider giving the repository a star!**

💬 Feedback, suggestions, and contributions are welcome.

🚀 *Turning workforce data into explainable, actionable insights through analytics and machine learning.*
