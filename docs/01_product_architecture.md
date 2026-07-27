# PeoplePulse AI – Enterprise Workforce Intelligence Platform
## Complete Product Architecture Document
### Version 1.0 | Confidential | Internal Product Design

---

## 1. BUSINESS PROBLEM STATEMENT

Fortune 500 enterprises are drowning in workforce data but starving for actionable insight. HR teams manage headcount decisions worth billions of dollars annually, yet their tooling remains fragmented across 15–30 disparate systems: HRIS, ATS, LMS, payroll, performance platforms, engagement surveys, and compensation benchmarking tools. The result:

- **Strategic decisions are reactive, not predictive.** CHROs discover attrition surges after resignations spike, not 6 months before early signals emerge.
- **Business partners lack real-time workforce context.** HRBPs supporting a 5,000-person business unit operate off quarterly static reports instead of live operational dashboards.
- **Talent acquisition runs blind.** Recruiting teams cannot correlate hiring sources to 18-month performance outcomes, making cost-per-quality-hire an unknowable metric.
- **Compensation equity is a legal risk, not a managed metric.** Pay equity analysis happens annually in spreadsheets, not continuously through automated flagging.
- **Executive reporting consumes 30–40% of HR analytics team time** manually assembling data from disconnected systems for board presentations.

PeoplePulse AI solves this by becoming the **single intelligence layer** across all HR data sources — unifying data ingestion, transformation, predictive modeling, and executive-grade visualization in one enterprise SaaS platform.

---

## 2. BUSINESS GOALS

### Primary Goals
1. **Reduce voluntary attrition by 15–25%** through predictive flight-risk modeling with intervention workflows
2. **Compress time-to-insight from 2 weeks to 2 hours** for standard HR analytics requests
3. **Eliminate manual HR reporting** for weekly, monthly, and quarterly board-level decks
4. **Enable proactive workforce planning** with 12–18 month headcount forecasting integrated with financial planning cycles
5. **Reduce pay equity litigation risk** through continuous, automated compensation disparity monitoring

### Commercial Goals
1. Land enterprise accounts (5,000+ employees) at $150K–$500K ARR
2. Achieve 130%+ net revenue retention through module expansion and seat growth
3. Build a proprietary HR data benchmark network across 500+ enterprise customers
4. Establish API ecosystem with 50+ HRIS/ATS integrations by Year 2

---

## 3. STAKEHOLDERS

### Internal Product Stakeholders
| Role | Primary Concern | Success Metric |
|------|----------------|----------------|
| CHRO | Strategic workforce narrative | Board-ready insight in < 30 min |
| HR Director | Operational efficiency | Report generation time reduction |
| HR Business Partner | Real-time team health data | Daily active usage |
| Talent Acquisition Lead | Pipeline analytics & source quality | Cost-per-quality-hire visibility |
| Total Rewards Manager | Compensation equity & benchmarking | Pay equity gap detection |
| L&D Manager | Skills gap analysis & training ROI | Learning outcome correlation |
| HR Analyst | Data quality & analytical depth | Self-serve query capability |

### Executive & Governance Stakeholders
| Role | Concern |
|------|---------|
| CFO | Workforce cost modeling, budget vs. actuals |
| CEO | Organizational health index, succession readiness |
| Legal/Compliance | Pay equity, ADA, EEOC compliance |
| IT/Security | Data governance, SSO, SOC 2 compliance |
| Finance | Headcount planning integration with FP&A |

---

## 4. FUNCTIONAL REQUIREMENTS

### FR-001: Data Ingestion & Integration
- Native connectors for Workday, SAP SuccessFactors, Oracle HCM, BambooHR, ADP, UKG
- ATS connectors: Greenhouse, Lever, iCIMS, Workable, SmartRecruiters
- LMS connectors: Cornerstone, SAP Litmos, Docebo
- Payroll connectors: ADP, Paychex, Gusto, Rippling
- Custom REST/SOAP API connector builder
- File-based ingestion: SFTP/CSV/Excel with schema mapping UI
- Real-time webhooks for event-driven data refresh
- Change Data Capture (CDC) for incremental sync

### FR-002: People Analytics Dashboards
- Executive workforce overview (headcount, attrition, span of control)
- Attrition analytics (voluntary, involuntary, regrettable, by cohort)
- Headcount planning & forecast dashboard
- Hiring funnel analytics (sourcing, time-to-fill, offer acceptance)
- Compensation analytics with pay equity heatmaps
- Engagement & sentiment pulse dashboard
- Diversity, equity & inclusion (DEI) metrics
- Succession & talent pipeline health
- Learning & development effectiveness

### FR-003: Predictive Analytics & ML
- Flight risk prediction (30/60/90-day attrition probability per employee)
- Talent acquisition quality prediction (new-hire success scoring)
- High-potential employee identification (HIPO model)
- Workforce demand forecasting (12-18 month projection)
- Compensation anomaly detection (pay equity flagging)
- Burnout risk scoring (workload + engagement signals)
- Succession readiness scoring

### FR-004: Workforce Planning Module
- Headcount request workflow (create, approve, track)
- Scenario modeling: growth, contraction, M&A
- Skills inventory and gap analysis
- Org design simulation (spans, layers, cost modeling)
- Budget vs. actuals variance tracking
- Integration with financial planning tools (Anaplan, Adaptive Insights, Workday Adaptive)

### FR-005: Report & Insight Generation
- Natural language query interface ("What is our 90-day regrettable attrition trend by department?")
- Automated weekly/monthly/quarterly HR digest reports
- Board presentation slide deck auto-generation
- Scheduled report delivery via email/Slack/Teams
- Custom report builder with drag-and-drop
- Benchmark comparisons against industry peers (anonymized)

### FR-006: Alerts & Action Workflows
- Real-time flight-risk alerts to HRBPs
- Compensation equity threshold breach notifications
- Headcount budget variance alerts
- Engagement score decline early warnings
- Configurable alert routing rules
- Integration with HRIS to trigger corrective actions

### FR-007: Data Governance & Security
- Row-level security (HR sees all; HRBP sees their business unit)
- PII masking for analyst-level access
- Full audit trail for all data access and exports
- Data residency controls (US, EU, APAC)
- GDPR/CCPA compliance tooling
- Data lineage visualization
- Master data management for employee golden record

---

## 5. NON-FUNCTIONAL REQUIREMENTS

### Performance
- Dashboard load time < 2 seconds for standard views (P95)
- NLP query response < 5 seconds
- ML model inference < 500ms per employee record
- Batch ETL processing: 1M employee records within 4 hours
- Support 500+ concurrent enterprise users per tenant

### Reliability & Availability
- 99.9% SLA for production environment (< 8.7 hours downtime/year)
- 99.95% for enterprise tier
- RTO (Recovery Time Objective): < 1 hour
- RPO (Recovery Point Objective): < 15 minutes
- Multi-AZ deployment with active-passive failover

### Scalability
- Horizontal scaling to support tenants from 500 to 500,000 employees
- Multi-tenant architecture with tenant isolation
- Data volume: support up to 10 years of historical HR data per tenant
- API: 10,000 requests/minute burst capacity

### Security
- SOC 2 Type II certified
- ISO 27001 compliant
- GDPR Article 25 (privacy by design)
- HIPAA-compliant data handling for benefits-adjacent data
- AES-256 encryption at rest; TLS 1.3 in transit
- Zero-trust network architecture
- Penetration testing: quarterly

### Compliance
- EEOC/OFCCP reporting standards
- EU AI Act compliance for ML model decisions
- CCPA, LGPD, PDPA compliance
- SOX-compliant audit logging
- Bi-annual third-party compliance audit

---

## 6. USER PERSONAS

### Persona 1: Victoria Chen – CHRO
- **Company:** 18,000-employee global manufacturing firm
- **Goal:** Present a compelling workforce narrative to the board in < 30 minutes
- **Pain Points:** Spends 8 hours/week waiting for her analyst team to assemble data; gets conflicting numbers from HR vs. Finance systems
- **PeoplePulse Usage:** Executive dashboard, auto-generated board slides, trend narratives, benchmark comparisons
- **Success:** "I walked into the board meeting with a fresh deck generated this morning."

### Persona 2: Marcus Williams – HR Business Partner (Tech Division)
- **Company:** 25,000-employee SaaS company
- **Goal:** Know which employees in his 2,200-person division are disengaged before they resign
- **Pain Points:** Finds out about attrition risk only when managers call him in a panic; no single view of team health
- **PeoplePulse Usage:** HRBP command center, flight risk alerts, team health scores, compensation equity by team
- **Success:** "I had a retention conversation 3 months before the employee would have left."

### Persona 3: Priya Nair – Talent Acquisition Director
- **Company:** High-growth fintech, 4,000 employees
- **Goal:** Understand which hiring channels produce employees who are still high performers at 18 months
- **Pain Points:** ATS data lives in Greenhouse; performance data lives in Workday; no one connects the dots
- **PeoplePulse Usage:** Talent acquisition analytics, source-to-performance correlation, offer acceptance funnel
- **Success:** "We shifted 40% of budget to LinkedIn Referrals after seeing the 18-month retention data."

### Persona 4: Rachel Kim – HR Analyst (People Analytics Team)
- **Company:** Fortune 100 retailer
- **Goal:** Build and maintain dashboards for the entire HR organization without heavy IT dependency
- **Pain Points:** Spends 60% of time extracting, cleaning, and joining data manually from 8 systems
- **PeoplePulse Usage:** ETL builder, custom dashboard creator, NLP query, ML model insights, scheduled reporting
- **Success:** "What used to take me 2 days now takes 20 minutes."

### Persona 5: David Osei – VP of Total Rewards
- **Company:** Global pharmaceutical company, 45,000 employees
- **Goal:** Proactively identify and correct pay equity gaps before they become legal issues
- **Pain Points:** Annual pay equity analysis is always backward-looking; no real-time monitoring
- **PeoplePulse Usage:** Compensation analytics, pay equity heatmaps, market benchmarking, anomaly alerts
- **Success:** "We identified and corrected 47 equity gaps before our annual review cycle."

---

## 7. END-TO-END PRODUCT ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          EXTERNAL DATA SOURCES                              │
│  Workday │ SAP HCM │ Greenhouse │ ADP │ Cornerstone │ Qualtrics │ Custom   │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │  REST API / SFTP / CDC / Webhooks
┌──────────────────────────────────▼──────────────────────────────────────────┐
│                         DATA INGESTION LAYER                                │
│   Airbyte / Custom Connectors   │   Apache Kafka (Event Streaming)         │
│   Schema Registry               │   Dead Letter Queue                      │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
┌──────────────────────────────────▼──────────────────────────────────────────┐
│                         DATA PLATFORM LAYER                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Raw Layer   │  │ Staging Layer│  │ Semantic Layer│  │ ML Feature   │  │
│  │  (S3/GCS)    │  │ (dbt Bronze) │  │ (dbt Gold)   │  │   Store      │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘  │
│                    Snowflake / BigQuery / Databricks                        │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
┌──────────────────────────────────▼──────────────────────────────────────────┐
│                        ML & ANALYTICS LAYER                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Flight Risk  │  │  HIPO Model  │  │  Workforce   │  │   Pay Equity │  │
│  │   Model      │  │              │  │  Forecaster  │  │   Monitor    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘  │
│                    MLflow │ SageMaker │ Vertex AI                          │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
┌──────────────────────────────────▼──────────────────────────────────────────┐
│                         APPLICATION LAYER                                   │
│  ┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐   │
│  │  Analytics API     │  │  Workflow Engine   │  │  NLP Query Engine  │   │
│  │  (FastAPI/GraphQL) │  │  (Temporal)        │  │  (LLM-powered)     │   │
│  └────────────────────┘  └────────────────────┘  └────────────────────┘   │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
┌──────────────────────────────────▼──────────────────────────────────────────┐
│                          PRESENTATION LAYER                                 │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐               │
│  │ Executive      │  │  HRBP Command  │  │   TA Analytics │               │
│  │ Dashboard      │  │  Center        │  │   Suite        │               │
│  └────────────────┘  └────────────────┘  └────────────────┘               │
│                    React + TypeScript + Recharts/D3                         │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 8. DATA FLOW ARCHITECTURE

### Ingestion Flow
```
Source System → Connector → Kafka Topic → Stream Processor → Raw Storage
                                              ↓
                                       Schema Validation
                                              ↓
                                       Dead Letter Queue (if invalid)
```

### Transformation Flow
```
Raw (S3) → dbt Bronze (cleaning, dedup) → dbt Silver (standardization)
         → dbt Gold (semantic models) → Semantic Layer (MetricFlow)
```

### ML Pipeline Flow
```
Feature Store ← dbt Gold Models
      ↓
Model Training (weekly retrain) → Model Registry → Model Serving (real-time)
      ↓
Prediction Store → Alert Engine → HRBP Notification
```

### Query Flow
```
User NLP Query → LLM Parser → SQL Generator → Semantic Layer → Results Cache
                                                                      ↓
                                                               Response Formatter → UI
```

---

## 9. HIGH-LEVEL SYSTEM DESIGN

### Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Frontend | React 18, TypeScript, TanStack Query, Recharts, D3 | Performance, type safety, rich visualization |
| API Gateway | AWS API Gateway + Kong | Rate limiting, auth, routing |
| Backend Services | FastAPI (Python), Node.js (TypeScript) | ML-native (Python), real-time (Node) |
| Data Warehouse | Snowflake (primary), BigQuery (option) | Multi-cloud, separation of compute/storage |
| Data Transformation | dbt Core + dbt Cloud | Version-controlled SQL transformations |
| Stream Processing | Apache Kafka + Kafka Streams | Real-time event processing |
| Orchestration | Apache Airflow + Prefect | Batch pipeline orchestration |
| ML Platform | MLflow + SageMaker | Experiment tracking, model deployment |
| Feature Store | Feast (on Redis + S3) | Real-time + offline feature serving |
| Workflow Engine | Temporal | Durable workflow execution |
| Caching | Redis Cluster | Sub-10ms query response |
| Search | OpenSearch | Full-text employee + insight search |
| Auth | Auth0 (OAuth 2.0, SAML 2.0) | Enterprise SSO, RBAC |
| Infrastructure | AWS (primary), Azure (option) | Multi-cloud enterprise requirements |
| Container Orchestration | EKS (Kubernetes) | Auto-scaling, resilience |
| IaC | Terraform + CDK | Infrastructure as code |
| Observability | Datadog + PagerDuty | APM, alerting, dashboards |
| CI/CD | GitHub Actions + ArgoCD | GitOps deployment |

### Microservices Architecture

| Service | Responsibility | Port |
|---------|---------------|------|
| `identity-service` | Auth, RBAC, tenant management | 8001 |
| `ingestion-service` | Connector management, data ingestion | 8002 |
| `transformation-service` | dbt pipeline orchestration | 8003 |
| `analytics-service` | Dashboard data APIs | 8004 |
| `ml-service` | Model inference, prediction serving | 8005 |
| `nlp-service` | Natural language query processing | 8006 |
| `alert-service` | Rule engine, notification dispatch | 8007 |
| `reporting-service` | Scheduled report generation | 8008 |
| `planning-service` | Headcount planning workflows | 8009 |
| `benchmark-service` | Industry benchmark aggregation | 8010 |
| `audit-service` | Audit trail, compliance logging | 8011 |
| `notification-service` | Email, Slack, Teams delivery | 8012 |

---

## 10. DASHBOARD ARCHITECTURE

### Dashboard Hierarchy
```
Platform
├── Executive Suite (CHRO/CEO/CFO)
│   ├── Organizational Health Index
│   ├── Workforce Snapshot
│   ├── Strategic Workforce Plan
│   └── Board Report Generator
├── People Analytics Hub (HR Directors / HR Analysts)
│   ├── Headcount & Attrition
│   ├── Compensation & Benefits
│   ├── Engagement & Sentiment
│   ├── Diversity & Inclusion
│   └── Learning & Development
├── HRBP Command Center (HRBPs)
│   ├── Team Health Score
│   ├── Flight Risk Monitor
│   ├── Manager Effectiveness
│   └── Action Tracker
├── Talent Acquisition Suite (TA Teams)
│   ├── Hiring Pipeline
│   ├── Source Analytics
│   ├── Time-to-Fill Tracker
│   └── Quality-of-Hire Report
└── Workforce Planning Console (Finance + HR)
    ├── Headcount Budget vs. Actuals
    ├── Scenario Planner
    ├── Skills Inventory
    └── Org Design Simulator
```

### Dashboard Component Library
- KPI Scorecards (with trend sparklines and benchmark comparison)
- Sankey Diagram (talent flow: hire → promote → transfer → exit)
- Cohort Retention Curves (survival analysis charts)
- Scatter Bubble Charts (performance vs. flight risk matrix)
- Heatmaps (pay equity, engagement by department × level)
- Org Tree Navigator (interactive hierarchy drill-down)
- Time-Series with Forecast Bands (headcount projections)
- Funnel Chart (hiring pipeline stages)
- Geographic Map (headcount distribution, remote vs. on-site)

---

## 11. ANALYTICS ARCHITECTURE

### Metric Framework (dbt Semantic Layer)

**People Metrics**
- Total Headcount (active, LOA, contractor, FTE equivalent)
- Headcount Growth Rate (MoM, QoQ, YoY)
- Span of Control (by level, by function)
- Regrettable Attrition Rate
- Voluntary Attrition Rate
- 90-day New Hire Attrition
- Internal Mobility Rate
- Promotion Rate
- Time in Role (median, by level)

**Talent Acquisition Metrics**
- Time to Fill (by role type, level, department)
- Time to Start
- Offer Acceptance Rate
- Source of Hire (by volume, quality, cost)
- Cost Per Hire
- Quality of Hire (composite: performance + retention + engagement at 12 months)
- Pipeline Conversion Rate (by stage, recruiter, role)
- Interview-to-Offer Ratio
- Candidate Experience Score (NPS)

**Compensation Metrics**
- Compa-Ratio Distribution
- Pay Equity Gap (by gender, ethnicity, age cohort)
- Total Compensation Benchmarking (50th, 75th, 90th percentile vs. market)
- Salary Band Penetration
- Compensation Change Frequency
- Benefits Utilization Rate
- Equity Grant Distribution

**Engagement Metrics**
- eNPS (Employee Net Promoter Score)
- Engagement Index Score
- Manager Effectiveness Score
- Sentiment Trend (from open-text analysis)
- Participation Rate (survey)
- Action Closure Rate (post-survey)

---

## 12. MACHINE LEARNING ARCHITECTURE

### Model 1: Flight Risk Predictor
- **Type:** Gradient Boosted Trees (XGBoost / LightGBM)
- **Target:** Probability of voluntary resignation within 30/60/90 days
- **Features:** tenure, compa-ratio, recent performance change, days since last promotion, manager change frequency, peer departure rate, engagement score trend, internal mobility history, commute distance, skills mismatch index
- **Training:** Weekly retrain on 24-month rolling window
- **Evaluation:** AUC-ROC, Precision@K (top 10% flagged), F1 at 0.5 threshold
- **Explainability:** SHAP values for individual employee explanations
- **Output:** Risk score (0–100) + top 3 SHAP contributors per employee

### Model 2: Quality-of-Hire Predictor
- **Type:** Ensemble (gradient boost + logistic regression)
- **Target:** Probability new hire achieves "meets/exceeds" performance at 12 months
- **Features:** source channel, recruiter, hiring manager, interview score, job match score, internal referral, location, function, level, candidate experience score
- **Training:** Monthly retrain, 36-month historical cohort
- **Output:** Score per candidate + per-source quality index

### Model 3: High-Potential (HIPO) Classifier
- **Type:** Multi-class classifier (potential tier: high/medium/standard)
- **Features:** performance trajectory, skill breadth, learning agility index, feedback sentiment, cross-functional project participation, manager nominations, external recognition
- **Training:** Annual with semi-annual refresh
- **Output:** HIPO tier + confidence score + development action recommendations

### Model 4: Workforce Demand Forecaster
- **Type:** Time-series ensemble (Prophet + LSTM)
- **Target:** Predicted headcount by department × function × level at 3/6/12/18 months
- **Features:** business unit plan, historical growth patterns, attrition seasonality, hiring lead time, open requisition trend, macroeconomic signals (optional)
- **Output:** Point forecast + 80%/95% confidence intervals

### Model 5: Pay Equity Anomaly Detector
- **Type:** Regression residual analysis + isolation forest
- **Target:** Unexplained pay variance after controlling for legitimate factors (level, tenure, performance, location, function)
- **Output:** Anomaly score per employee + disparity magnitude + statistical significance

### ML Ops Stack
- Experiment Tracking: MLflow
- Model Registry: MLflow Model Registry
- Feature Store: Feast (Redis online, S3/Parquet offline)
- Model Serving: FastAPI + SageMaker Endpoints (real-time) + Batch Transform (offline)
- Model Monitoring: Evidently AI (data drift, concept drift)
- Retraining Triggers: Performance degradation threshold OR scheduled cadence
- A/B Testing: Gradual model rollout with shadow mode evaluation

---

## 13. SAAS FEATURE ROADMAP

### Phase 1 – Foundation (Months 1–6)
- Core ETL platform with 10 native connectors (Workday, SAP, Greenhouse, ADP, BambooHR, UKG, Cornerstone, Lever, Qualtrics, Paychex)
- Standard HR metrics library (50+ metrics)
- Executive dashboard & HRBP command center
- Role-based access control
- Basic alerting engine
- Snowflake data warehouse integration
- SSO (SAML 2.0, OAuth 2.0)
- SOC 2 Type II certification audit begun

### Phase 2 – Intelligence Layer (Months 7–12)
- Flight risk ML model (v1)
- Natural language query (NLQ) engine
- Talent acquisition analytics suite
- Compensation equity monitoring
- Automated report delivery (email, Slack)
- 20 additional connectors
- dbt semantic layer
- GDPR compliance tooling

### Phase 3 – Predictive Planning (Months 13–18)
- Workforce demand forecasting
- Scenario planning & headcount modeling
- Quality-of-hire predictor
- DEI advanced analytics module
- Board presentation generator
- Skills inventory engine
- Benchmark network (anonymized industry data)
- Mobile app (iOS/Android)

### Phase 4 – Ecosystem & AI (Months 19–24)
- AI HR Co-pilot (conversational analytics)
- Full org design simulator
- Succession planning module
- Advanced HIPO modeling
- Public API & developer portal
- Partner marketplace (certified integrations)
- White-label licensing tier
- EU data residency (Frankfurt region)

---

## 14. ENTERPRISE FEATURES

### Security & Access Control
- SAML 2.0 / OAuth 2.0 SSO with Okta, Azure AD, Ping Identity
- Multi-factor authentication (enforced for all users)
- Row-level security by org hierarchy, business unit, geography
- Column-level masking for PII (name, SSN, salary, DOB) by role
- IP allowlisting and VPN-only access mode
- Service account management for API access

### Data Governance
- Data lineage visualization (source → transformation → dashboard)
- Data catalog with business glossary (metric definitions, calculation logic)
- Field-level audit trail (who accessed what, when, what was exported)
- Automated data quality scoring and alerts
- Master Data Management: employee golden record reconciliation
- Data retention policy engine (configurable per data type)

### Compliance & Reporting
- EEOC Workforce Data Report automation
- EU Works Council reporting templates
- Pay transparency reporting (for jurisdictions requiring it)
- OFCCP Affirmative Action Plan data export
- GDPR Subject Access Request (SAR) automated response
- Right to Erasure workflow with downstream cascade

### Enterprise Integration
- Webhooks for bi-directional data push to source systems
- Reverse sync: write HR actions back to HRIS (e.g., flag at-risk employee)
- iPaaS connectors: MuleSoft, Boomi, Workato certified
- FTP/SFTP scheduled file exchange
- ERP integration: SAP S/4HANA, Oracle Fusion
- FP&A integration: Anaplan, Adaptive Insights, Workday Financial

### SLA & Support
- 99.95% uptime SLA for Enterprise tier
- Dedicated Customer Success Manager (200+ seat accounts)
- Named Support Engineer (500+ seat accounts)
- 4-hour P1 response SLA; 1-hour for critical incidents
- Quarterly Business Reviews with ROI dashboard
- Dedicated Slack channel for enterprise accounts

---

## 15. PRODUCT DIFFERENTIATORS

1. **Explainable AI by default.** Every ML prediction surfaces the top contributing factors (SHAP-driven). HRBPs see not just "this employee is 82% flight risk" but "driven primarily by: 0 promotions in 3 years, 3 direct reports left in 6 months, compa-ratio at 78th percentile for tenure."

2. **The HR Semantic Layer.** PeoplePulse's proprietary dbt-powered semantic layer means every dashboard, NLQ answer, and report uses the same calculation logic. No more conflicting attrition numbers between HR and Finance.

3. **Cross-tenant Benchmarking Network.** Anonymized, privacy-preserving aggregation of workforce metrics across our customer base creates an industry benchmark dataset unavailable anywhere else — "Your 90-day new hire attrition is 2.3% vs. 4.1% for similar-sized tech companies."

4. **HRBP-First Design.** Competitors built executive dashboards. PeoplePulse invests equally in the HRBP layer — the operators who actually intervene with employees. The Command Center is the product's beating heart.

5. **Temporal Workflow Engine.** Unlike cron-based competitors, PeoplePulse uses Temporal for durable, auditable workflows. A flight-risk alert at 8am triggers a 5-step HRBP intervention sequence tracked to resolution — not a one-shot email that disappears.

6. **No-SQL Analytics for HR Teams.** The NLQ engine converts plain-English HR questions to SQL against the semantic layer. HR analysts without SQL skills get the same analytical depth as their data engineering colleagues.

7. **Embedded FP&A Bridge.** The only HR analytics platform with native two-way integration with Anaplan and Adaptive Insights — workforce plans and financial plans are one dataset, not two.

---

## 16. PROJECT FOLDER STRUCTURE

```
peoplepulse-ai/
├── apps/
│   ├── web/                          # React frontend
│   │   ├── src/
│   │   │   ├── components/
│   │   │   │   ├── charts/           # Recharts/D3 visualization components
│   │   │   │   ├── dashboards/       # Dashboard page compositions
│   │   │   │   ├── ui/               # Design system components
│   │   │   │   └── modules/          # Feature modules (TA, Compensation, etc.)
│   │   │   ├── hooks/                # Custom React hooks
│   │   │   ├── stores/               # Zustand state management
│   │   │   ├── api/                  # TanStack Query API clients
│   │   │   ├── types/                # TypeScript type definitions
│   │   │   └── utils/
│   │   ├── public/
│   │   └── vite.config.ts
│   │
│   ├── mobile/                       # React Native mobile app
│   │   ├── src/
│   │   │   ├── screens/
│   │   │   ├── navigation/
│   │   │   └── components/
│   │   └── app.json
│   │
│   └── storybook/                    # Component library documentation
│
├── services/
│   ├── analytics-service/            # FastAPI: dashboard data APIs
│   │   ├── app/
│   │   │   ├── routers/
│   │   │   ├── models/
│   │   │   ├── schemas/
│   │   │   └── core/
│   │   ├── tests/
│   │   ├── Dockerfile
│   │   └── pyproject.toml
│   │
│   ├── ml-service/                   # FastAPI: ML model inference
│   │   ├── app/
│   │   │   ├── models/               # Model loading & inference
│   │   │   ├── features/             # Feature engineering
│   │   │   └── routers/
│   │   ├── notebooks/                # Training notebooks
│   │   ├── tests/
│   │   └── Dockerfile
│   │
│   ├── ingestion-service/            # Connector management
│   ├── nlp-service/                  # Natural language query
│   ├── alert-service/                # Alert rule engine
│   ├── reporting-service/            # Report generation
│   ├── planning-service/             # Workforce planning
│   ├── identity-service/             # Auth & RBAC
│   ├── notification-service/         # Email/Slack/Teams
│   └── audit-service/                # Compliance logging
│
├── data/
│   ├── dbt/                          # dbt transformation project
│   │   ├── models/
│   │   │   ├── bronze/               # Raw source cleaning
│   │   │   ├── silver/               # Standardized models
│   │   │   └── gold/                 # Business semantic models
│   │   │       ├── people/
│   │   │       ├── talent_acquisition/
│   │   │       ├── compensation/
│   │   │       ├── engagement/
│   │   │       └── learning/
│   │   ├── tests/
│   │   ├── macros/
│   │   ├── seeds/
│   │   └── dbt_project.yml
│   │
│   ├── pipelines/                    # Airflow DAGs
│   │   ├── ingestion/
│   │   ├── transformation/
│   │   ├── ml_training/
│   │   └── reporting/
│   │
│   └── connectors/                   # Custom source connectors
│       ├── workday/
│       ├── sap_hcm/
│       ├── greenhouse/
│       ├── adp/
│       └── base/                     # Abstract connector class
│
├── ml/
│   ├── flight_risk/
│   │   ├── training/
│   │   ├── evaluation/
│   │   ├── features/
│   │   └── serving/
│   ├── quality_of_hire/
│   ├── hipo_classifier/
│   ├── workforce_forecaster/
│   ├── pay_equity_detector/
│   └── shared/
│       ├── feature_engineering/
│       ├── evaluation_framework/
│       └── model_utils/
│
├── infra/
│   ├── terraform/
│   │   ├── modules/
│   │   │   ├── eks/
│   │   │   ├── snowflake/
│   │   │   ├── kafka/
│   │   │   └── redis/
│   │   ├── environments/
│   │   │   ├── dev/
│   │   │   ├── staging/
│   │   │   └── prod/
│   │   └── main.tf
│   │
│   ├── kubernetes/
│   │   ├── base/
│   │   ├── overlays/
│   │   │   ├── dev/
│   │   │   ├── staging/
│   │   │   └── prod/
│   │   └── argocd/
│   │
│   └── helm/
│       ├── peoplepulse/
│       └── shared/
│
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── cd.yml
│   │   ├── ml-training.yml
│   │   └── security-scan.yml
│   ├── CODEOWNERS
│   └── pull_request_template.md
│
├── docs/
│   ├── architecture/
│   ├── api/                          # OpenAPI specs
│   ├── runbooks/
│   ├── adr/                          # Architecture Decision Records
│   └── onboarding/
│
├── scripts/
│   ├── setup/
│   ├── migrations/
│   └── seed/
│
├── tests/
│   ├── e2e/                          # Playwright tests
│   ├── integration/
│   └── performance/                  # k6 load tests
│
├── docker-compose.yml                # Local development
├── docker-compose.test.yml
├── Makefile
└── README.md
```

---

## 17. GITHUB REPOSITORY STRUCTURE

### Repository Strategy: Monorepo with Nx
```
GitHub Organization: peoplepulse-ai

Primary Repo: peoplepulse-ai/platform       (monorepo — all services)
Secondary Repos:
  peoplepulse-ai/ml-models                  (ML training code, separate for MLOps)
  peoplepulse-ai/connector-sdk              (public SDK for custom connectors)
  peoplepulse-ai/docs                       (public documentation)
  peoplepulse-ai/infra                      (infrastructure as code, restricted access)
  peoplepulse-ai/benchmark-data-pipeline    (private, sensitive data processing)
```

### Branch Strategy
```
main          → Production (protected, requires 2 approvals + passing checks)
develop       → Integration branch (requires 1 approval)
staging       → Pre-production (auto-deploys from develop after QA gate)
feat/*        → Feature branches (from develop)
fix/*         → Hotfix branches
release/*     → Release candidates
chore/*       → Infrastructure, dependency updates
```

### GitHub Actions Workflows
- `ci.yml`: lint, test, build, security scan (Snyk) on all PRs
- `cd.yml`: deploy to staging (develop merge) → prod (main merge, manual approval)
- `ml-training.yml`: weekly ML model retraining pipeline trigger
- `security-scan.yml`: weekly SAST/DAST, dependency audit
- `perf-test.yml`: k6 load test on staging before every release
- `compliance-check.yml`: monthly data governance policy validation

### Key GitHub Configurations
- CODEOWNERS: ML models owned by `@ml-team`, infra by `@platform-eng`
- Branch protection: all pushes to main require PR + CI pass + security scan pass
- Dependabot: enabled for npm, Python, Docker base images
- Secret scanning: enabled (blocks commits with credentials)
- Actions environments: `staging` and `production` with required reviewers

---

*Document Version: 1.0 | Architecture Team: PeoplePulse AI*
*Classification: Confidential – Internal Product Design*
*Next Review: Quarterly*
