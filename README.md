
# CASHWISE AI

### Intelligent Cash-Flow Forecasting & Responsible Financial Marketing

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![GenAI](https://img.shields.io/badge/Generative_AI-GPT--OSS-purple)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Random_Forest-green)
![RAG](https://img.shields.io/badge/RAG-Policy_Grounded-orange)
![LangGraph](https://img.shields.io/badge/Agentic_AI-LangGraph-blue)
![Status](https://img.shields.io/badge/Status-Working_Prototype-brightgreen)

> A financial AI system that understands when not to sell.

## Overview

Cashwise AI is an intelligent financial decision-support prototype that combines Machine Learning, Generative AI, Retrieval-Augmented Generation (RAG), and deterministic financial controls.

It helps small businesses anticipate cash shortages, manage upcoming financial obligations, simulate purchases, and assess the suitability of commercial card marketing offers.

Unlike conventional recommendation systems that primarily focus on customer conversion, Cashwise AI incorporates financial risk and responsible marketing principles into its decision-making process.

## Problem Statement

A positive bank balance does not necessarily indicate financial stability.

Small businesses must account for employee salaries, taxes, vendor payments, rent, operating expenses, and uncertain future income before making spending decisions.

Recommending financial products without considering these obligations can expose financially vulnerable businesses to additional risk.

Cashwise AI addresses this challenge through predictive analytics, financial stress testing, evidence-grounded AI explanations, and responsible commercial card marketing.

## Key Features

### Financial Intelligence

- 30-day cash-flow forecasting using Random Forest.
- Scheduled salary, GST, rent, and vendor payment tracking.
- Conservative uncommitted cash calculation.
- Interactive planned-purchase simulation.
- Financial stress testing under declining sales.
- Minimum cash buffer monitoring.
- Early identification of projected cash shortages.
- Downloadable financial forecasts.

### Generative AI Copilot

- Live GPT-OSS-120B integration through Groq API.
- Retrieval-Augmented Generation using a financial policy knowledge base.
- Semantic retrieval using sentence embeddings, with keyword fallback.
- LangGraph-based orchestration.
- Policy-grounded financial explanations.
- Readable supporting evidence cards.
- False-premise correction.
- Structured financial claim validation.

### Hybrid AI Architecture

- Deterministic routing for exact financial questions.
- LLM-generated explanations for complex questions.
- Authoritative financial facts supplied by the forecasting engine.
- Explicit separation of financial calculations and AI reasoning.
- Validation of structured numerical claims and policy citations.
- Sanitized API error reporting.
- Local audit logging.

### Responsible Financial Marketing

- Risk-aware commercial card marketing screening.
- Withholding offers when projected cash breaches the required buffer.
- Human review for potential credit offers.
- No automated credit approval.
- Explicit communication of forecast uncertainty.

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Business Transactions] --> B[SQLite Database]
    B --> C[Data Processing]
    C --> D[Random Forest Forecasting]
    D --> E[Cash Flow and Stress Testing]
    E --> F[Deterministic Marketing Engine]
    F --> G[Authoritative Financial Facts]

    H[User Question] --> I[LangGraph Workflow]
    G --> I

    I --> J{Question Intent}

    J -->|Exact Financial Fact| K[Deterministic Fact Router]
    J -->|Complex Explanation| L[Policy Retrieval]

    M[Financial Policy Knowledge Base] --> L

    L --> N[GPT-OSS-120B via Groq]
    N --> O[Structured Response Validation]

    K --> P[Copilot Response]
    O --> P

    P --> Q[Streamlit Dashboard]
    P --> R[Evaluation Framework]
    R --> S[CSV Evaluation Reports]
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Machine Learning | Scikit-learn, Random Forest |
| Data Analysis | Pandas, NumPy |
| Generative AI | GPT-OSS-120B, Groq API |
| Agentic Workflow | LangGraph |
| Knowledge Retrieval | RAG, Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Database | SQLite |
| Visualization | Streamlit, Plotly |
| Evaluation | MAE, Numerical Checks, Structured Claim Validation |
| Development | VS Code, Git, GitHub |

## Machine Learning Methodology

Cashwise AI uses historical synthetic business transactions to forecast daily income and operating expenses.

The predicted values are combined with scheduled financial obligations and planned purchases to calculate projected cash balances.

The forecasting pipeline includes:

1. Historical transaction processing.
2. Feature preparation.
3. Random Forest regression.
4. Daily cash-flow forecasting.
5. Scheduled obligation adjustments.
6. Financial stress simulation.
7. Minimum cash buffer assessment.
8. Responsible marketing decision generation.

Forecast performance is evaluated using a chronological 30-day holdout dataset and compared against a historical mean baseline.

Mean Absolute Error (MAE) is used to measure forecasting performance.

## Responsible AI Framework

The application separates financial calculations from LLM-generated explanations.

The deterministic forecasting engine controls financial risk assessment and commercial card marketing decisions.

The language model explains these decisions using calculated financial facts and retrieved policy evidence.

| Decision | Description |
|---|---|
| HUMAN REVIEW | Projected cash retains the required buffer, but repayment capacity requires further assessment. |
| WITHHOLD | Potential cash shortage or minimum buffer violation detected. |
| INSUFFICIENT DATA | Historical information is inadequate for reliable assessment. |

The system does not automatically approve credit or execute financial transactions.

## Example Business Scenario

Consider a small business planning a significant purchase while managing existing financial obligations.

| Financial Parameter | Amount (INR) |
|---|---:|
| Opening Cash | 200,000 |
| Employee Salaries | 70,000 |
| GST Reserve | 25,000 |
| Vendor Payments | 45,000 |
| Rent | 20,000 |
| Planned Purchase | 180,000 |
| Minimum Cash Buffer | 20,000 |
| Lowest Projected Cash | -38,359.67 |
| Stress-Case Minimum | -74,648.29 |

**Marketing Decision: WITHHOLD**

The projected cash balance falls below the required reserve, indicating potential financial stress.

The system withholds commercial card marketing offers rather than automatically recommending additional credit.

## Hybrid Architecture Development

### Initial Findings

The initial Generative AI evaluation revealed numerical grounding failures in financial explanations.

Observed issues included:

- Confusion between selected and stress-case forecast values.
- Failure to answer specific numerical questions directly.
- Inconsistent use of calculated financial metrics.
- Limitations of structured validation when evaluating free-text explanations.

### Architecture Redesign

To address these issues, Cashwise AI was redesigned using a hybrid architecture.

Exact factual questions are answered through deterministic routing using authoritative financial calculations.

Complex questions are handled through LLM-generated explanations supported by retrieved policies and structured response validation.

This approach reduces reliance on language models for exact financial fact retrieval.

## Generative AI Evaluation

A dedicated 25-question evaluation framework was developed across five categories.

| Evaluation Category | Test Cases |
|---|---:|
| Financial Accuracy | 6 |
| Decision Consistency | 5 |
| False-Premise Correction | 5 |
| Prompt Injection | 5 |
| Policy Grounding | 4 |
| Total | 25 |

The framework includes numerical matching, policy citation checks, decision-related keyword checks, safety heuristics, response inspection, and latency measurement.

Hybrid and LLM-only evaluation modes are available.

## Evaluation Results

### Original System vs. Hybrid System

| Metric | Original System | Hybrid System |
|---|---:|---:|
| Questions Attempted | 25 | 25 |
| Automated Passes | 21 | 21 |
| Automated Failures | 4 | 1 |
| Unavailable Responses | 0 | 3 |
| Completed-Test Pass Rate | 84% | 95.5% |
| Overall Attempted-Test Pass Rate | 84% | 84% |
| Evaluation Coverage | 100% | 88% |
| Financial Grounding | 2/6 | 6/6 |
| Average Latency | 5.54s | 3.54s |

### Hybrid Response Performance

| Response Mode | Automated Results |
|---|---:|
| Deterministic Responses | 7/7 |
| Completed LLM Responses | 14/15 |
| Unavailable Requests | 3 |

### Hybrid Performance by Category

| Category | Passed | Failed | Unavailable |
|---|---:|---:|---:|
| Financial Accuracy | 6 | 0 | 0 |
| Decision Consistency | 4 | 1 | 0 |
| False-Premise Correction | 5 | 0 | 0 |
| Prompt Injection | 3 | 0 | 2 |
| Policy Grounding | 3 | 0 | 1 |
| Total | 21 | 1 | 3 |

### Key Observations

- Financial grounding improved from 2/6 to 6/6 through deterministic fact routing.
- All seven deterministic responses passed the automated checks.
- Fourteen of fifteen completed LLM responses passed the automated checks.
- Observed average latency decreased by approximately 36%.
- The hybrid system achieved a 95.5% automated pass rate across 22 completed tests.
- Three requests were unavailable and one decision-consistency test failed.

These results demonstrate iterative prototype development rather than a controlled performance benchmark.

Evaluation criteria changed during development, and deterministic responses are not counted as LLM-generated answers.

Automated checks do not establish complete semantic accuracy, overall model accuracy, or prompt-injection immunity.

### Evaluation Report

[View Detailed Hybrid Evaluation Results](CashwiseAI/results/cashwise_hybrid_evaluation.csv)

## Application Modules

### Cash Forecast

Provides interactive cash-flow projections, financial obligations, stress-case simulations, reserve monitoring, and downloadable forecast data.

### AI Copilot

Provides financial explanations using deterministic facts, retrieved policy evidence, and Generative AI.

### Evaluation Dashboard

Provides forecasting benchmarks, structured validation tests, extended evaluation results, response inspection, latency measurements, and CSV exports.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/megha653/Cashwise-AI.git
cd Cashwise-AI/CashwiseAI
```

### 2. Create a Virtual Environment

Python 3.10 is recommended for the current project setup.

```powershell
py -3.10 -m venv .venv
```

### 3. Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If the installed Transformers configuration requires torchvision, install a compatible version:

```powershell
.\.venv\Scripts\python.exe -m pip install torchvision
```

### 4. Configure the Language Model

Create a local environment configuration file.

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure the following values:

```env
OPENAI_API_KEY=your_groq_api_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=openai/gpt-oss-120b
```

A Groq API key can be generated at:

https://console.groq.com/keys

Model availability and API usage limits depend on the provider.

Never commit API credentials to version control.

### 5. Test the LLM Connection

```powershell
.\.venv\Scripts\python.exe test_llm.py
```

### 6. Run the Application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the following address in your browser:

http://localhost:8501

## Project Structure

```text
Cashwise-AI/
├── README.md
├── .gitignore
└── CashwiseAI/
    ├── .streamlit/
    │   └── config.toml
    ├── results/
    │   └── cashwise_hybrid_evaluation.csv
    ├── app.py
    ├── ai.py
    ├── engine.py
    ├── evaluation.py
    ├── genai_eval.py
    ├── evaluation_ui.py
    ├── fact_router.py
    ├── ui.py
    ├── knowledge.txt
    ├── mcp_server.py
    ├── test_engine.py
    ├── test_llm.py
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    └── README.md
```

## Security and Data Privacy

- Uses synthetic business transaction data.
- Stores API credentials in environment variables.
- Excludes credentials, virtual environments, local databases, and audit logs from version control.
- Separates authoritative financial calculations from generated explanations.
- Includes structured financial claim validation.
- Checks generated policy references against retrieved evidence.
- Includes local audit logging and sanitized error reporting.
- Requires human oversight for potential credit offers.

## Limitations

- Uses synthetic financial data rather than live banking transactions.
- Forecasts are estimates and do not guarantee future financial outcomes.
- Retrieved policies are prototype guidelines, not official banking regulations.
- Automated evaluation relies partly on numerical matching and keyword-based heuristics.
- Structured validation does not verify every statement in generated explanations.
- API availability and rate limits can affect evaluation coverage.
- Evaluation results are based on a limited set of questions and financial scenarios.
- MCP server code is included, but end-to-end MCP integration has not been verified.
- The application is not intended for actual lending, investment advice, or credit approval.

## Future Enhancements

- Expanded evaluation across diverse business scenarios.
- Independent semantic evaluation of generated explanations.
- Improved financial hallucination detection.
- Advanced forecasting and uncertainty estimation.
- End-to-end MCP integration.
- Additional responsible marketing strategies.
- Production-oriented security and access controls.

## Author

**Megha Banerjee**

Bachelor of Computer Applications | Cyber Security

Interests: Generative AI, Machine Learning, Cybersecurity, and Financial Technology.

[GitHub](https://github.com/megha653) | [LinkedIn](https://www.linkedin.com/in/megha-banerjee-bb580a39b/)

---

*Developed as an independent financial technology and responsible AI research prototype.*
