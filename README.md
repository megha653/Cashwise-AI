# Cashwise AI
Synthetic small-business cash-flow and responsible marketing prototype. No banking connection or credit approval.

## Windows PowerShell (Python 3.11 recommended)
```
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```
No activation needed. Forecast dashboard works without API credentials. For AI copy `.env.example` to `.env`, enter your own API key and model; provider charges may apply. First retrieval downloads a public embedding model. Without key the agent returns a deterministic offline explanation. Never commit .env.

## Architecture
Random forest daily income/operating expense forecasts; chronological holdout and mean baseline MAE. Scheduled obligations on fixed scenario days 5/10/15/25. SQLite synthetic transaction table generated at launch. Semantic RAG uses normalized sentence embeddings and cosine similarity against a fictional five-rule policy corpus. LangGraph runs retrieval, generation and a limited phrase check. Marketing decision is deterministic, never delegated to the LLM. MCP server exposes forecast and policy search via stdio (`python mcp_server.py`); configure in an MCP client separately. The dashboard uses direct Python calls, not MCP transport.

## Tests
`python -m unittest test_engine.py` (using venv Python). Test stress scenario and positive balance. LLM evaluation requires a configured provider and human review; no measured LLM accuracy claimed. Phrase filter is not comprehensive protection. Forecasts are synthetic and not validated for actual businesses. No actual GST calculation, payment execution, card eligibility or conversion prediction. Do not enter personal or real financial data. Audit logs record only decision and status.

## Version 2
No-new-sales uncommitted cash excludes daily operating costs and is not a spending guarantee. The separate forecast includes estimated operating costs and sales. The stress curve applies an additional 30% reduction to selected scenario income. Scheduled payment markers use assumed dates. The minimum buffer is adjustable. The evaluation tab compares chronological holdout MAE against a training mean and tests structured claim validation. Live evaluation requires an API key and model download; it checks four numeric fields and one decision, not arbitrary prose. Policies are fictional; the buffer control overrides the default example in P01.
