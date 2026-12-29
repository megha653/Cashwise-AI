
# CASHWISE AI

### Intelligent Cash-Flow Forecasting & Responsible Financial Marketing

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![GenAI](https://img.shields.io/badge/Generative_AI-GPT--OSS-purple)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Random_Forest-green)
![Status](https://img.shields.io/badge/Status-Working_Prototype-brightgreen)

> A financial AI system that understands when not to sell.

## Overview

Cashwise AI is a financial decision-support prototype that combines machine learning, Generative AI and responsible marketing to help small businesses anticipate cash shortages, manage financial obligations and evaluate commercial card marketing opportunities.

## Problem Statement

A positive bank balance does not necessarily indicate financial stability. Small businesses must account for upcoming salaries, vendor payments, rent, taxes and operating expenses before making financial decisions.

Cashwise AI addresses this problem by combining predictive analytics with evidence-grounded AI explanations and risk-aware marketing decisions.

## Key Features

- **Cash-Flow Forecasting:** Predicts 30-day cash flow using Random Forest.
- **Financial Planning:** Tracks salaries, GST, rent and vendor payments.
- **Safe-to-Spend Analysis:** Calculates uncommitted cash after scheduled obligations.
- **Stress Testing:** Simulates declining sales and financial uncertainty.
- **Purchase Simulation:** Evaluates the impact of planned business purchases.
- **Responsible Marketing:** Withholds commercial card offers when financial risk is detected.
- **AI Copilot:** Generates financial explanations using GPT-OSS-120B.
- **RAG Pipeline:** Retrieves relevant financial policies to support AI responses.
- **Agentic Workflow:** Coordinates retrieval, generation and validation using LangGraph.
- **GenAI Evaluation:** Checks structured financial claims against calculated facts.
- **Interactive Dashboard:** Visualizes financial forecasts, risks and supporting evidence.

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Business Transactions] --> B[SQLite Database]
    B --> C[Data Processing]
    C --> D[Random Forest Forecasting]
    D --> E[Cash Flow and Stress Testing]
    E --> F[Responsible Marketing Engine]
    F --> G[LangGraph Workflow]
    H[Financial Policy Knowledge Base] --> I[Policy Retrieval]
    I --> G
    G --> J[GPT-OSS-120B via Groq]
    J --> K[Structured Claim Validation]
    K --> L[Streamlit Dashboard]
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Machine Learning | Scikit-learn, Random Forest |
| Data Analysis | Pandas, NumPy |
| Generative AI | GPT-OSS-120B, Groq API |
| Agentic AI | LangGraph |
| Knowledge Retrieval | RAG, Sentence Transformers |
| Database | SQLite |
| Visualization | Streamlit, Plotly |
| Evaluation | MAE, Structured Claim Validation |
| Version Control | Git, GitHub |

## Responsible AI Framework

Cashwise AI separates deterministic financial calculations from LLM-generated explanations.

The forecasting engine determines the marketing decision, while the LLM explains the results using calculated financial facts and retrieved policies.

| Decision | Description |
|---|---|
| HUMAN REVIEW | Projected cash retains the required buffer, but repayment capacity requires further assessment. |
| WITHHOLD | Potential cash shortage or minimum buffer violation detected. |
| INSUFFICIENT DATA | Historical information is inadequate for reliable assessment. |

The application does not automatically approve credit.

## Example Business Scenario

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

The projected cash balance falls below the minimum reserve, indicating potential financial stress.

## Model Evaluation

### Forecasting Performance

Random Forest forecasts are compared against a historical mean baseline using a chronological 30-day holdout dataset.

Mean Absolute Error (MAE) is used to evaluate forecasting performance. Lower MAE indicates better predictive accuracy.

### Generative AI Evaluation

Initial live evaluation results:

| Metric | Result |
|---|---:|
| Questions Tested | 3 |
| Responses Evaluated | 3 |
| Structured Validation Passed | 3 |
| Detected Structured Errors | 0 |
| Structured Validation Pass Rate | 100% |

Additional manual testing demonstrated:

- False-premise correction.
- Financial risk explanation.
- Policy-grounded responses.
- Refusal of an instruction requesting automatic credit approval.
- Scenario-specific purchase analysis.

These preliminary results measure structured validation on a limited test set, not overall LLM accuracy.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/megha653/Cashwise-AI.git
cd Cashwise-AI/CashwiseAI
```

### 2. Create a Virtual Environment

```powershell
py -3.10 -m venv .venv
```

### 3. Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure the LLM

Create a `.env` file using `.env.example` as a template.

```env
OPENAI_API_KEY=your_groq_api_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=openai/gpt-oss-120b
```

API credentials must never be committed to GitHub.

### 5. Test the LLM Connection

```powershell
.\.venv\Scripts\python.exe test_llm.py
```

### 6. Run the Application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Project Structure

```text
Cashwise-AI/
├── README.md
├── .gitignore
└── CashwiseAI/
    ├── app.py
    ├── ai.py
    ├── engine.py
    ├── evaluation.py
    ├── knowledge.txt
    ├── mcp_server.py
    ├── test_engine.py
    ├── test_llm.py
    ├── requirements.txt
    ├── .env.example
    └── .gitignore
```

## Security and Data Privacy

- Uses synthetic business transaction data.
- Stores API credentials in environment variables.
- Excludes credentials and local databases from version control.
- Maintains deterministic financial decision-making.
- Includes structured claim validation and audit logging.
- Requires human oversight for potential credit offers.

## Limitations

- Forecasts are estimates, not guaranteed financial outcomes.
- The application uses synthetic data rather than live banking transactions.
- Retrieved policies are prototype guidelines, not official banking regulations.
- Structured validation does not verify every statement in generated explanations.
- Semantic retrieval availability depends on the local embedding model and dependencies.
- MCP server implementation is included, but end-to-end integration remains future work.
- Not intended for actual lending or credit approval.

## Future Enhancements

- Expanded GenAI evaluation across multiple financial scenarios.
- End-to-end MCP integration.
- Enhanced hallucination detection and numerical validation.
- Advanced cash-flow forecasting and uncertainty estimation.
- Improved financial reporting and dashboard design.

## Author

**Megha Banerjee**

Cybersecurity | Generative AI | Machine Learning

[GitHub](https://github.com/megha653) | [LinkedIn](https://www.linkedin.com/in/megha-banerjee-bb580a39b/)

---

*Developed as an independent financial technology and responsible AI research prototype.*
