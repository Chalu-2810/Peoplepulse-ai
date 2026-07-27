# ============================================================
# PeoplePulse AI — Streamlit Application Dockerfile
# Multi-stage build: smaller final image, faster rebuilds via layer caching
# ============================================================

FROM python:3.11-slim AS base

WORKDIR /app

# System dependencies needed by pyodbc (SQL Server) and psycopg2 (Postgres)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    curl \
    libpq-dev \
    unixodbc-dev \
    && rm -rf /var/lib/apt/lists/*

# ── Dependency layer (cached separately from app code for faster rebuilds) ──
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Application code ──────────────────────────────────────────
COPY streamlit_app/ ./streamlit_app/
COPY data/PeoplePulse_HR_Dataset.csv ./data/PeoplePulse_HR_Dataset.csv
COPY ml_models/attrition_predictions.csv ./ml_models/attrition_predictions.csv

WORKDIR /app/streamlit_app

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD curl --fail http://localhost:8501/_stcore/health || exit 1

ENTRYPOINT ["streamlit", "run", "Home.py", \
            "--server.port=8501", \
            "--server.address=0.0.0.0", \
            "--server.headless=true"]
