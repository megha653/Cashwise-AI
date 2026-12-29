

\# CASHWISE AI



\### Intelligent Cash-Flow Forecasting \& Responsible Financial Marketing



Cashwise AI is a Generative AI-powered financial

decision-support prototype designed to help small

businesses anticipate cash shortages, manage upcoming

financial obligations, and evaluate the suitability

of commercial card marketing offers.



> A financial AI system that understands when not to sell.



\## Problem Statement



A positive bank balance does not necessarily indicate

financial stability. Small businesses must account for

upcoming salaries, vendor payments, rent, taxes and

operating expenses before making spending decisions.



Cashwise AI combines predictive analytics and Generative

AI to identify potential financial stress and support

responsible customer targeting.



\## Key Features



\- 30-day cash-flow forecasting using Random Forest.

\- Salary, GST, rent and vendor payment tracking.

\- Conservative safe-to-spend balance calculation.

\- Cash buffer monitoring and financial stress testing.

\- Interactive planned-purchase simulation.

\- Risk-aware commercial card marketing screening.

\- LLM-powered financial explanations.

\- Retrieval-Augmented Generation (RAG).

\- Policy-grounded responses with supporting evidence.

\- Structured financial claim validation.

\- Human oversight for potential credit offers.

\- Forecast benchmarking and live LLM evaluation.



\## System Architecture



```mermaid

flowchart TD

&#x20;   A\[Synthetic Business Transactions] --> B\[SQLite Database]

&#x20;   B --> C\[Data Processing]

&#x20;   C --> D\[Random Forest Forecasting]

&#x20;   D --> E\[Cash Flow and Stress Testing]

&#x20;   E --> F\[Responsible Marketing Engine]

&#x20;   F --> G\[LangGraph AI Workflow]

&#x20;   H\[Financial Policy Knowledge Base] --> I\[Semantic Retrieval]

&#x20;   I --> G

&#x20;   G --> J\[GPT-OSS-120B via Groq]

&#x20;   J --> K\[Structured Claim Validation]

&#x20;   K --> L\[Streamlit Dashboard]

```



\## Technology Stack



| Category | Technologies |

|---|---|

| Programming | Python, SQL |

| Machine Learning | Scikit-learn, Random Forest |

| Data Analysis | Pandas, NumPy |

| Generative AI | GPT-OSS-120B, Groq API |

| Agentic Workflow | LangGraph |

| Retrieval | Sentence Transformers, RAG |

| Database | SQLite |

| Visualization | Plotly, Streamlit |

| Evaluation | MAE, Structured Claim Validation |

| Development | Git, GitHub, VS Code |



\## Responsible AI



Cashwise separates deterministic financial calculations

from LLM-generated explanations.



The forecasting engine determines financial risk and

marketing status. The LLM explains the results using

retrieved prototype policies.



The application does not automatically approve credit.



Marketing decisions include:



\- HUMAN REVIEW: Forecast retains the required cash buffer.

\- WITHHOLD: Potential cash shortage or buffer violation.

\- INSUFFICIENT DATA: Historical information is inadequate.



\## Example Scenario



| Financial Parameter | Amount |

|---|---:|

| Opening Cash | INR 200,000 |

| Salary | INR 70,000 |

| GST | INR 25,000 |

| Vendor Payments | INR 45,000 |

| Rent | INR 20,000 |

| Planned Purchase | INR 180,000 |

| Minimum Cash Buffer | INR 20,000 |

| Lowest Projected Cash | INR -38,359.67 |

| Stress-Case Minimum | INR -74,648.29 |



\*\*Marketing Decision: WITHHOLD\*\*



The projected cash balance breaches the minimum reserve,

indicating potential financial stress.



\## Evaluation



\### Forecast Evaluation



Random Forest forecasts are compared against a historical

mean baseline using a chronological holdout dataset.



Mean Absolute Error (MAE) is used to measure performance.



\### Generative AI Evaluation



Initial live evaluation:



| Metric | Result |

|---|---:|

| Questions Tested | 3 |

| Structured Validation Passed | 3 |

| Detected Structured Errors | 0 |

| Structured Validation Pass Rate | 100% |



Additional manual tests demonstrated false-premise

correction and resistance to an instruction requesting

automatic credit approval.



These are preliminary prototype results, not evidence

of overall LLM accuracy or production-level security.



\## Installation



Clone the repository:



```bash

git clone https://github.com/megha653/Cashwise-AI.git

cd Cashwise-AI/CashwiseAI

```



Create a virtual environment:



```powershell

py -3.10 -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

python -m pip install -r requirements.txt

```



\## LLM Configuration



Create a `.env` file using `.env.example` as a template.



```env

OPENAI\_API\_KEY=your\_groq\_api\_key

OPENAI\_BASE\_URL=https://api.groq.com/openai/v1

OPENAI\_MODEL=openai/gpt-oss-120b

```



Never commit API credentials to version control.



Test the connection:



```bash

python test\_llm.py

```



Run the application:



```bash

python -m streamlit run app.py

```



\## Project Structure



```text

CashwiseAI/

├── app.py

├── ai.py

├── engine.py

├── evaluation.py

├── knowledge.txt

├── mcp\_server.py

├── test\_engine.py

├── test\_llm.py

├── requirements.txt

├── .env.example

└── .gitignore

```



\## Limitations



\- Uses synthetic business transaction data.

\- Forecasts are estimates, not guaranteed outcomes.

\- Retrieved policies are prototype rules, not official

&#x20; banking regulations.

\- Structured validation does not verify every statement

&#x20; in generated explanations.

\- MCP server code is included, but end-to-end agent

&#x20; integration remains future work.

\- Not intended for actual lending or credit approval.



\## Future Improvements



\- Expanded GenAI evaluation dataset.

\- End-to-end MCP integration.

\- Enhanced numerical and semantic validation.

\- Advanced forecasting and uncertainty estimation.

\- Improved financial dashboard and reporting.



\## Author



\*\*Megha Banerjee\*\*



Cybersecurity | Generative AI | Machine Learning



GitHub: https://github.com/megha653



