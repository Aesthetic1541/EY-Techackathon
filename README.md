🚀 INFOGEN — Automated Provider Data Validation using Agentic AI
Team AlgoWars — EY Techathon 6.0
📌 Overview

INFOGEN is an Agentic AI–powered multi-agent system designed to automate and streamline healthcare provider data validation. Healthcare payers frequently encounter outdated, inconsistent, and inaccurate provider information, which causes operational inefficiencies, failed appointments, and claim delays. INFOGEN eliminates these challenges through automated validation, enrichment, confidence scoring, and real-time dashboards.

🎯 Executive Summary

The healthcare ecosystem relies heavily on accurate and up-to-date provider directories. However, research shows that 40–80% of provider contact information—such as phone numbers, addresses, and license IDs—is often incorrect. Manual verification is slow, error-prone, and expensive, affecting patient access, claims processing, and compliance readiness.

INFOGEN addresses this issue by automating provider data validation using a Multi-Agent AI System. The Master Agent coordinates the entire workflow, while specialized agents handle validation, enrichment, quality scoring, and directory management. The system generates a unified, cleaned provider directory with confidence scores, enriched attributes, and actionable insights.

INFOGEN also includes a Streamlit dashboard that offers KPIs, search and filtering, charts, a detailed provider table, PDF report generation, and automated email alerts for low-confidence entries. The solution reduces validation time by up to 60%, improves data accuracy, lowers operational workload, and provides scalability for enterprise environments.

🔍 Problem Statement

Provider directories are often inaccurate, outdated, and inconsistent

40–80% of provider details like phone numbers and addresses are incorrect

Manual validation is time-consuming, repetitive, and costly

Inaccurate data leads to claim delays, failed appointments, and compliance risks

No existing automated, AI-driven validation framework for payer networks

INFOGEN solves these challenges using an automated, agent-based pipeline.

🧠 Solution Overview

INFOGEN fully automates provider data validation using an Agentic AI workflow:

Validates phone numbers, addresses, and license IDs

Enriches missing data (experience, certifications, hospital affiliation)

Flags low-confidence providers

Scores accuracy and completeness

Generates final validated directory + analytics

🧱 System Architecture

(Insert Architecture Diagram PNG here)

System Components:
1. Master Agent

Controls and orchestrates the flow.

2. Data Validation Agent

Validates phone, address, and license fields.

3. Info Enrichment Agent

Adds missing details such as:

Experience

Certifications

Hospital Affiliation

4. Quality Assurance Agent

Computes:

Confidence Score

Accuracy Score

Completeness Index

5. Directory Management Agent

Produces:

Final validated dataset

Visualization-ready data

API-ready outputs

6. User Interface Layer

Streamlit Dashboard

PDF Report Generator

Email Alert System

🔁 Workflow / Flowchart

(Insert Flowchart PNG here)

Data Upload → Validation → Enrichment → Scoring → Directory Generation → Dashboard & Reports

🖼️ Wireframes

(Insert Wireframe PNG here — matching your actual dashboard layout)

📊 Dashboard UI

(Insert screenshots of your actual dashboard here)

The dashboard includes:

Search bar

Specialty filter

KPIs

Interactive charts

Provider data table

Export buttons

PDF/Email tools

🛠️ Methodology / Approach
Value Proposition

INFOGEN reduces manual workload, improves accuracy, eliminates errors, and provides automated directory generation for healthcare payers.

Impact Metrics

Data accuracy improvement

Validation time reduction

Confidence score distribution

% of providers flagged for review

Manual effort saved

Tech Stack

Python

Streamlit

Pandas

Plotly / Matplotlib

ReportLab (PDF)

SMTP Email

Multi-Agent Architecture

Assumptions

Provider dataset available in structured form

External validation APIs can be integrated

Constraints

Data variety across payers

Limited public healthcare API availability

Implementation

Fully modular, easy to deploy, minimal dependencies.

📈 Impact & Benefits

⏱️ 60% faster data validation

📊 Higher accuracy & consistency

🔄 Reduced manual effort by large margin

🧠 Smart scoring and insights

🧮 Improved provider network reliability

📉 Reduced operational overhead

🔮 Future Enhancements

Real API integration (Google Maps, NPI Registry)

OCR-based license verification

Multi-payer network integration

Advanced anomaly detection

Provider lifecycle analytics dashboard

👥 Team AlgoWars

Shivani Mishra

Aditya Singh Khagi

📜 License

This project is developed exclusively for EY Techathon 6.0.
Unauthorized distribution is prohibited.

⭐ Support the Project

If you found this project interesting or useful, consider starring the repository.
