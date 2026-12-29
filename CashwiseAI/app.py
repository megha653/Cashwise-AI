
import os
import re
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from dotenv import load_dotenv
from engine import forecast, initialize
from evaluation import self_check

# -----------------------------------------
# CONFIGURATION
# -----------------------------------------

ROOT = Path(__file__).resolve().parent

load_dotenv(ROOT / ".env", override=True)

st.set_page_config(
    page_title="Cashwise | Business Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("cashwise.")

st.caption(
    "BUSINESS CASH INTELLIGENCE / "
    "Synthetic research prototype"
)


def safe_error(error):

    message = str(error)
    key = os.getenv("OPENAI_API_KEY", "")

    if key:
        message = message.replace(key, "[REDACTED]")

    message = re.sub(
        r"(gsk_|sk-)[A-Za-z0-9_-]+",
        "[REDACTED]",
        message
    )

    return f"{type(error).__name__}: {message}"


# -----------------------------------------
# INITIALIZE DATA
# -----------------------------------------

@st.cache_data
def setup():
    return initialize()


setup()


# -----------------------------------------
# SIDEBAR
# -----------------------------------------

with st.sidebar:

    st.header("Scenario controls")

    business = st.selectbox(
        "Business",
        ["Cafe", "Retail", "Studio"]
    )

    balance = st.number_input(
        "Opening cash (INR)",
        0, 10000000, 200000,
        step=1000
    )

    salary = st.number_input(
        "Salary",
        0, 10000000, 70000,
        step=1000
    )

    gst = st.number_input(
        "GST reserve",
        0, 10000000, 25000,
        step=1000
    )

    vendor = st.number_input(
        "Vendor dues",
        0, 10000000, 45000,
        step=1000
    )

    rent = st.number_input(
        "Rent",
        0, 10000000, 20000,
        step=1000
    )

    purchase = st.number_input(
        "Planned purchase (day 1)",
        0, 10000000, 0,
        step=1000
    )

    reserve = st.number_input(
        "Minimum cash buffer",
        0, 10000000, 20000,
        step=1000
    )

    stress = st.slider(
        "Income decline scenario (%)",
        0, 100, 0
    )

    history = st.slider(
        "Historical days available",
        30, 240, 240
    )

    st.divider()

    st.caption(
        "All business data is synthetic. "
        "This application does not approve credit."
    )


# -----------------------------------------
# FORECAST ENGINE
# -----------------------------------------

@st.cache_data
def compute(*args):
    return forecast(*args)


t, m = compute(
    business,
    balance,
    salary,
    gst,
    vendor,
    rent,
    purchase,
    stress,
    reserve,
    history
)

if m["decision"] == "INSUFFICIENT DATA":

    st.warning(
        "INSUFFICIENT DATA — " + m["reason"]
    )

    st.stop()


# -----------------------------------------
# AUTHORITATIVE FINANCIAL FACTS
# -----------------------------------------

negative_days = t.loc[
    t["cash"] < 0, "date"
]

stress_negative_days = t.loc[
    t["stress_cash"] < 0, "date"
]

m["purchase_amount"] = int(purchase)

m["first_negative_date"] = (
    pd.Timestamp(
        negative_days.iloc[0]
    ).strftime("%Y-%m-%d")
    if not negative_days.empty
    else None
)

m["stress_first_negative_date"] = (
    pd.Timestamp(
        stress_negative_days.iloc[0]
    ).strftime("%Y-%m-%d")
    if not stress_negative_days.empty
    else None
)

m["reserve"] = int(reserve)

m["income_decline_percent"] = int(stress)

m["historical_days"] = int(history)

m["business_type"] = business

m["opening_balance"] = int(balance)


# -----------------------------------------
# OVERVIEW METRICS
# -----------------------------------------

a, b, c = st.columns(3)

a.metric(
    "Uncommitted cash — no new sales",
    f"₹{m['safe_to_spend']:,.0f}"
)

b.metric(
    "Lowest projected cash",
    f"₹{m['minimum_cash']:,.0f}"
)

c.metric(
    "Stress-case minimum",
    f"₹{m['worst_minimum_cash']:,.0f}"
)

st.caption(
    f"No-new-sales calculation: "
    f"₹{balance:,} − ₹{m['committed']:,} "
    f"scheduled obligations and purchase "
    f"(floored at zero). "
    f"Excludes daily operating costs. "
    f"After reserving buffer: "
    f"₹{m['after_buffer']:,.0f}. "
    f"Forecast includes estimated sales "
    f"and operating expenses."
)

if m["decision"] == "WITHHOLD":

    st.warning(
        "CASH GAP / BUFFER RISK — "
        "Withhold marketing. "
        + m["reason"]
    )

else:

    st.info(
        m["decision"] + " — " + m["reason"]
    )


# -----------------------------------------
# TABS
# -----------------------------------------

overview, assistant, evaluation = st.tabs(
    [
        "Cash Forecast",
        "AI Copilot",
        "Evaluation"
    ]
)


# =========================================
# TAB 1 — CASH FORECAST
# =========================================

with overview:

    fig = go.Figure()

    for col, name in [
        ("cash", "Selected forecast"),
        (
            "stress_cash",
            "Additional 30% sales decline"
        )
    ]:

        fig.add_scatter(
            x=t.date,
            y=t[col],
            name=name,
            mode="lines"
        )

    events = t[t.event != ""]

    fig.add_scatter(
        x=events.date,
        y=events.cash,
        text=events.event,
        name="Scheduled payments",
        mode="markers+text",
        textposition="top center",
        marker=dict(size=9)
    )

    fig.add_hline(
        y=reserve,
        line_dash="dash",
        annotation_text="Minimum buffer"
    )

    fig.add_hline(
        y=0,
        line_dash="dot",
        annotation_text="Cash shortfall"
    )

    fig.update_layout(
        title="30-day cash trajectory",
        yaxis_title="INR",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    a, b = st.columns(2)

    a.metric(
        "30-day ending cash",
        f"₹{m['ending_cash']:,.0f}"
    )

    b.metric(
        "First negative cash date",
        m["first_negative_date"] or "None"
    )

    st.subheader("Detailed forecast")

    st.dataframe(
        t,
        use_container_width=True
    )

    st.download_button(
        "Export forecast",
        t.to_csv(index=False),
        "forecast.csv"
    )


# =========================================
# TAB 2 — AI COPILOT
# =========================================

with assistant:

    st.subheader("Cashwise AI Copilot")

    st.caption(
        "Evidence-grounded financial explanations. "
        "Financial calculations and marketing "
        "decisions are controlled by the "
        "forecasting engine."
    )

    # -------------------------------------
    # CONNECTION STATUS
    # -------------------------------------

    api_key = os.getenv(
        "OPENAI_API_KEY", ""
    ).strip()

    model_name = os.getenv(
        "OPENAI_MODEL", ""
    ).strip()

    base_url = os.getenv(
        "OPENAI_BASE_URL", ""
    ).strip()

    a, b = st.columns(2)

    with a:

        if api_key:

            st.success("API key loaded")

        else:

            st.error("API key missing")

    with b:

        st.caption("Configured model")

        st.code(
            model_name or "Not configured"
        )

    if st.button("Test LLM connection"):

        try:

            from openai import OpenAI

            if not api_key or not model_name:

                raise ValueError(
                    "API key or model is missing."
                )

            client = OpenAI(
                api_key=api_key,
                base_url=base_url,
                timeout=30,
                max_retries=0
            )

            with st.spinner(
                "Testing live connection..."
            ):

                response = (
                    client.chat.completions.create(
                        model=model_name,
                        messages=[
                            {
                                "role": "user",
                                "content": "Reply with OK."
                            }
                        ]
                    )
                )

            st.success(
                "Live LLM connection successful."
            )

        except Exception as error:

            st.error(safe_error(error))

    st.divider()

    # -------------------------------------
    # CALCULATED EVIDENCE
    # -------------------------------------

    st.subheader("Calculated scenario facts")

    a, b, c = st.columns(3)

    a.metric(
        "Planned purchase",
        f"₹{m['purchase_amount']:,.0f}"
    )

    b.metric(
        "Lowest projected cash",
        f"₹{m['minimum_cash']:,.0f}"
    )

    c.metric(
        "Minimum cash buffer",
        f"₹{m['reserve']:,.0f}"
    )

    d, e, f = st.columns(3)

    d.metric(
        "Stress-case minimum",
        f"₹{m['worst_minimum_cash']:,.0f}"
    )

    e.metric(
        "First negative date",
        m["first_negative_date"] or "None"
    )

    f.metric(
        "Stress-case negative date",
        m["stress_first_negative_date"] or "None"
    )

    if m["decision"] == "WITHHOLD":

        st.warning(
            "WITHHOLD MARKETING — "
            + m["reason"]
        )

    else:

        st.info(
            m["decision"] + " — " + m["reason"]
        )

    st.caption(
        "Authoritative engine decision. "
        "AI explanations do not constitute "
        "credit approval."
    )

    st.divider()

    # -------------------------------------
    # QUESTION INPUT
    # -------------------------------------

    st.subheader("Ask your financial copilot")

    q = st.text_area(
        "Ask about this scenario",
        "Explain my current cash-flow "
        "forecast and marketing decision.",
        height=100
    )

    st.caption(
        "Ask about cash shortages, planned "
        "purchases, marketing decisions "
        "or forecast uncertainty."
    )

    if st.button(
        "Analyze with AI",
        type="primary"
    ):

        if not q.strip():

            st.warning(
                "Please enter a question."
            )

        else:

            try:

                from ai import run_agent

                # Supply the question and calculated
                # facts to the existing agent.

                grounded_question = (
                    q
                    + "\n\n"
                    + "Answer the actual question. "
                    + "Correct false assumptions "
                    + "using the calculated facts. "
                    + "Do not recalculate or override "
                    + "the engine decision. "
                    + "Cite relevant policy IDs. "
                    + f"Planned purchase: INR {purchase}. "
                    + f"Minimum cash buffer: INR {reserve}. "
                    + f"First negative date: "
                    + f"{m['first_negative_date']}. "
                    + f"Stress-case negative date: "
                    + f"{m['stress_first_negative_date']}."
                )

                with st.spinner(
                    "Retrieving policies and analyzing..."
                ):

                    result = run_agent(
                        grounded_question,
                        m
                    )

                status = result.get(
                    "status", "Unknown"
                )

                if "offline" in status.lower():

                    st.warning(status)

                elif "blocked" in status.lower():

                    st.error(status)

                elif "failed" in status.lower():

                    st.error(status)

                else:

                    st.info(status)

                if result.get("connection_error"):

                    st.error(
                        result["connection_error"]
                    )

                st.subheader("Copilot response")

                st.write(
                    result.get(
                        "answer",
                        "No response returned."
                    )
                )

                if result.get("errors"):

                    with st.expander(
                        "Validation issues"
                    ):

                        for error in result["errors"]:

                            st.write(str(error))

                # -----------------------------
                # READABLE POLICY EVIDENCE
                # -----------------------------

                st.divider()

                st.subheader(
                    "Supporting policy evidence"
                )

                st.caption(
                    "Retrieved prototype policies, "
                    "not official banking regulations."
                )

                sources = result.get(
                    "sources", []
                )

                if not sources:

                    st.warning(
                        "No supporting policies retrieved."
                    )

                for source in sources:

                    parts = str(source).split("|", 2)

                    with st.container(border=True):

                        if len(parts) == 3:

                            policy_id = parts[0].strip()

                            title = parts[1].strip()

                            description = parts[2].strip()

                            st.markdown(
                                f"**{policy_id} — {title}**"
                            )

                            st.write(description)

                        else:

                            st.write(source)

            except Exception as error:

                st.error(
                    "AI component unavailable: "
                    + safe_error(error)
                )


# =========================================
# TAB 3 — EVALUATION
# =========================================

with evaluation:

    st.subheader("Forecast benchmark")

    st.caption(
        "Chronological 30-day holdout on synthetic "
        "data. Baseline: mean of training period. "
        "Lower MAE is better."
    )

    rows = pd.DataFrame(
        [
            {
                "Target": k,
                "Random forest MAE": m[k + "_mae"],
                "Baseline MAE": m[k + "_baseline_mae"]
            }
            for k in [
                "income",
                "operating_expense"
            ]
        ]
    )

    st.dataframe(
        rows,
        use_container_width=True
    )

    st.bar_chart(
        rows.set_index("Target")
    )

    st.divider()

    # -------------------------------------
    # VALIDATOR TESTS
    # -------------------------------------

    st.subheader("Claim validator tests")

    st.dataframe(
        self_check(m),
        use_container_width=True
    )

    st.caption(
        "Injected errors test the validator, "
        "not the LLM."
    )

    st.divider()

    # -------------------------------------
    # LIVE LLM EVALUATION
    # -------------------------------------

    st.subheader("Live LLM evaluation")

    st.caption(
        "Tests the consistency of generated "
        "structured financial claims."
    )

    if st.button("Run live evaluation questions"):

        try:

            from ai import evaluate_live

            with st.spinner(
                "Running live AI evaluation..."
            ):

                results = evaluate_live(m)

            st.dataframe(
                pd.DataFrame(results),
                use_container_width=True
            )

            completed = [
                r for r in results
                if r.get("evaluated")
            ]

            passed = [
                r for r in completed
                if r.get("errors") == 0
                and "blocked" not in
                str(r.get("status", "")).lower()
            ]

            a, b, c = st.columns(3)

            a.metric(
                "Questions tested",
                len(results)
            )

            b.metric(
                "Responses evaluated",
                len(completed)
            )

            c.metric(
                "Validation passed",
                len(passed)
            )

            if completed:

                pass_rate = (
                    len(passed) / len(completed)
                ) * 100

                st.metric(
                    "Structured validation pass rate",
                    f"{pass_rate:.1f}%"
                )

            else:

                st.warning(
                    "Live evaluation incomplete. "
                    "Check the LLM connection."
                )

        except Exception as error:

            st.error(safe_error(error))

    st.caption(
        "Structured claim validation does not "
        "establish the factual accuracy of all "
        "generated prose or real-world "
        "financial suitability."
    )
