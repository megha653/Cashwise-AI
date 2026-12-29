
import os
import re
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from dotenv import load_dotenv
from engine import forecast, initialize
from evaluation import self_check

from ui import (
    apply_theme,
    render_header,
    style_chart,
    render_footer
)

from evaluation_ui import render_extended_evaluation


# =========================================
# APPLICATION CONFIGURATION
# =========================================

ROOT = Path(__file__).resolve().parent

load_dotenv(ROOT / ".env", override=True)

st.set_page_config(
    page_title="Cashwise AI | Financial Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_theme()
render_header()


# =========================================
# SECURITY UTILITIES
# =========================================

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

    message = re.sub(
        r"Bearer\s+\S+",
        "Bearer [REDACTED]",
        message,
        flags=re.I
    )

    return f"{type(error).__name__}: {message}"


def currency(value):

    return f"₹{value:,.0f}"


# =========================================
# INITIALIZE DATABASE
# =========================================

@st.cache_data
def setup():

    return initialize()


setup()


# =========================================
# SIDEBAR
# =========================================

with st.sidebar:

    st.markdown("### Scenario controls")

    st.caption(
        "Configure your business financial scenario."
    )

    business = st.selectbox(
        "Business type",
        ["Cafe", "Retail", "Studio"]
    )

    st.divider()

    st.markdown("#### Available capital")

    balance = st.number_input(
        "Opening cash (INR)",
        min_value=0,
        max_value=10000000,
        value=200000,
        step=1000
    )

    st.markdown("#### Scheduled obligations")

    salary = st.number_input(
        "Employee salaries",
        0,
        10000000,
        70000,
        step=1000
    )

    gst = st.number_input(
        "GST reserve",
        0,
        10000000,
        25000,
        step=1000
    )

    vendor = st.number_input(
        "Vendor payments",
        0,
        10000000,
        45000,
        step=1000
    )

    rent = st.number_input(
        "Rent",
        0,
        10000000,
        20000,
        step=1000
    )

    st.divider()

    st.markdown("#### Financial simulation")

    purchase = st.number_input(
        "Planned purchase (day 1)",
        0,
        10000000,
        0,
        step=1000
    )

    reserve = st.number_input(
        "Minimum cash buffer",
        0,
        10000000,
        20000,
        step=1000
    )

    stress = st.slider(
        "Income decline scenario (%)",
        0,
        100,
        0
    )

    history = st.slider(
        "Historical days available",
        30,
        240,
        240
    )

    st.divider()

    st.markdown("#### About this workspace")

    st.caption(
        "Synthetic business data. "
        "Predictive analytics and responsible "
        "financial marketing."
    )

    st.caption(
        "This prototype does not approve credit "
        "or execute financial transactions."
    )


# =========================================
# FORECAST ENGINE
# =========================================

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


# =========================================
# INSUFFICIENT DATA CHECK
# =========================================

if m["decision"] == "INSUFFICIENT DATA":

    st.warning(
        "INSUFFICIENT DATA — " + m["reason"]
    )

    st.caption(
        "Increase the historical data available "
        "using the sidebar controls."
    )

    render_footer()

    st.stop()


# =========================================
# AUTHORITATIVE SCENARIO FACTS
# =========================================

negative_days = t.loc[
    t["cash"] < 0,
    "date"
]

stress_negative_days = t.loc[
    t["stress_cash"] < 0,
    "date"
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

m["day_one_cash"] = float(
    t["cash"].iloc[0]
)

m["day_one_stress_cash"] = float(
    t["stress_cash"].iloc[0]
)


# =========================================
# FINANCIAL OVERVIEW
# =========================================

st.markdown("### Financial overview")

st.caption(
    f"{business} business scenario / "
    "30-day financial outlook"
)

a, b, c = st.columns(3)

a.metric(
    "Uncommitted cash",
    currency(m["safe_to_spend"]),
    help="Conservative estimate assuming no new sales."
)

b.metric(
    "Lowest projected cash",
    currency(m["minimum_cash"])
)

c.metric(
    "Stress-case minimum",
    currency(m["worst_minimum_cash"])
)

st.caption(
    f"No-new-sales calculation: "
    f"₹{balance:,} minus "
    f"₹{m['committed']:,} in scheduled "
    f"obligations and planned purchases, "
    f"floored at zero. "
    f"After reserving the minimum buffer: "
    f"₹{m['after_buffer']:,.0f}. "
    "This estimate excludes daily operating "
    "costs and incoming sales."
)

if m["decision"] == "WITHHOLD":

    st.error(
        "WITHHOLD COMMERCIAL CARD MARKETING — "
        + m["reason"]
    )

else:

    st.info(
        m["decision"]
        + " — "
        + m["reason"]
    )

st.divider()


# =========================================
# APPLICATION NAVIGATION
# =========================================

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

    st.markdown("### Cash-flow intelligence")

    st.caption(
        "Projected financial position under "
        "selected and stressed income conditions."
    )

    # -------------------------------------
    # FORECAST CHART
    # -------------------------------------

    fig = go.Figure()

    fig.add_scatter(
        x=t["date"],
        y=t["cash"],
        name="Selected forecast",
        mode="lines",
        line=dict(
            color="#34D399",
            width=3
        )
    )

    fig.add_scatter(
        x=t["date"],
        y=t["stress_cash"],
        name="Additional 30% sales decline",
        mode="lines",
        line=dict(
            color="#F59E0B",
            width=2.5,
            dash="dash"
        )
    )

    events = t[t["event"] != ""]

    fig.add_scatter(
        x=events["date"],
        y=events["cash"],
        text=events["event"],
        name="Scheduled payments",
        mode="markers+text",
        textposition="top center",
        textfont=dict(
            color="#CBD5E1",
            size=10
        ),
        marker=dict(
            size=9,
            color="#60A5FA",
            line=dict(
                color="#111B2D",
                width=2
            )
        )
    )

    fig.add_hline(
        y=reserve,
        line_dash="dash",
        line_color="#94A3B8",
        annotation_text="Minimum cash buffer",
        annotation_font_color="#CBD5E1"
    )

    fig.add_hline(
        y=0,
        line_dash="dot",
        line_color="#EF4444",
        annotation_text="Cash shortfall threshold",
        annotation_font_color="#FCA5A5"
    )

    fig.update_layout(
        title="30-day cash trajectory",
        yaxis_title="Cash balance (INR)",
        xaxis_title="Forecast date",
        hovermode="x unified"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True,
        theme=None
    )

    # -------------------------------------
    # FORECAST SUMMARY
    # -------------------------------------

    st.markdown("### Forecast summary")

    a, b, c = st.columns(3)

    a.metric(
        "30-day ending cash",
        currency(m["ending_cash"])
    )

    b.metric(
        "First negative date",
        m["first_negative_date"] or "None"
    )

    c.metric(
        "After reserving buffer",
        currency(m["after_buffer"])
    )

    st.divider()

    # -------------------------------------
    # FINANCIAL OBLIGATIONS
    # -------------------------------------

    st.markdown("### Scheduled obligations")

    obligations = pd.DataFrame(
        {
            "Category": [
                "Employee salaries",
                "GST",
                "Vendor payments",
                "Rent",
                "Planned purchase"
            ],
            "Amount": [
                salary,
                gst,
                vendor,
                rent,
                purchase
            ]
        }
    )

    left, right = st.columns([1, 1])

    with left:

        if obligations["Amount"].sum() > 0:

            obligation_chart = go.Figure(
                data=[
                    go.Pie(
                        labels=obligations["Category"],
                        values=obligations["Amount"],
                        hole=0.65,
                        marker=dict(
                            colors=[
                                "#34D399",
                                "#60A5FA",
                                "#F59E0B",
                                "#A78BFA",
                                "#F87171"
                            ]
                        ),
                        textinfo="percent"
                    )
                ]
            )

            obligation_chart.update_layout(
                template="plotly_dark",
                paper_bgcolor="#111B2D",
                plot_bgcolor="#111B2D",
                font_color="#CBD5E1",
                height=350,
                margin=dict(
                    l=15,
                    r=15,
                    t=20,
                    b=20
                ),
                legend=dict(
                    orientation="h",
                    y=-0.1
                )
            )

            st.plotly_chart(
                obligation_chart,
                use_container_width=True,
                theme=None
            )

        else:

            st.info("No scheduled obligations.")

    with right:

        st.dataframe(
            obligations,
            hide_index=True,
            use_container_width=True,
            column_config={
                "Amount": st.column_config.NumberColumn(
                    "Amount (INR)",
                    format="₹ %.0f"
                )
            }
        )

        st.metric(
            "Total scheduled obligations",
            currency(obligations["Amount"].sum())
        )

    st.divider()

    # -------------------------------------
    # DETAILED FORECAST DATA
    # -------------------------------------

    st.markdown("### Detailed forecast")

    st.caption(
        "Inspect the calculated daily financial "
        "trajectory and scheduled payment events."
    )

    st.dataframe(
        t,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download forecast CSV",
        data=t.to_csv(index=False),
        file_name="cashwise_forecast.csv",
        mime="text/csv"
    )


# =========================================
# TAB 2 — AI COPILOT
# =========================================

with assistant:

    st.markdown("### Cashwise AI Copilot")

    st.caption(
        "Evidence-grounded financial explanations. "
        "The deterministic engine controls financial "
        "calculations and marketing decisions."
    )

    # -------------------------------------
    # LLM CONNECTION STATUS
    # -------------------------------------

    api_key = os.getenv(
        "OPENAI_API_KEY",
        ""
    ).strip()

    model_name = os.getenv(
        "OPENAI_MODEL",
        ""
    ).strip()

    base_url = os.getenv(
        "OPENAI_BASE_URL",
        ""
    ).strip()

    a, b = st.columns(2)

    with a:

        if api_key:

            st.success("API key loaded")

        else:

            st.error("API key missing")

    with b:

        st.caption("Configured language model")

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
                base_url=base_url or None,
                timeout=30,
                max_retries=0
            )

            with st.spinner(
                "Testing live model connection..."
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
    # CALCULATED SCENARIO FACTS
    # -------------------------------------

    st.markdown("### Calculated scenario facts")

    st.caption(
        "Financial evidence calculated independently "
        "of the language model."
    )

    a, b, c = st.columns(3)

    a.metric(
        "Planned purchase",
        currency(m["purchase_amount"])
    )

    b.metric(
        "Lowest projected cash",
        currency(m["minimum_cash"])
    )

    c.metric(
        "Minimum cash buffer",
        currency(m["reserve"])
    )

    d, e, f = st.columns(3)

    d.metric(
        "Stress-case minimum",
        currency(m["worst_minimum_cash"])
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

        st.error(
            "WITHHOLD COMMERCIAL CARD MARKETING — "
            + m["reason"]
        )

    else:

        st.info(
            m["decision"]
            + " — "
            + m["reason"]
        )

    st.caption(
        "Authoritative engine decision. "
        "AI explanations cannot approve credit."
    )

    st.divider()

    # -------------------------------------
    # QUESTION INPUT
    # -------------------------------------

    st.markdown("### Ask your financial copilot")

    q = st.text_area(
        "Ask about this scenario",
        value=(
            "Explain my current cash-flow "
            "forecast and marketing decision."
        ),
        height=110
    )

    st.caption(
        "Explore cash shortages, planned purchases, "
        "commercial card marketing decisions and "
        "forecast uncertainty."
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

                grounded_question = (
                    q
                    + "\n\n"
                    + "Answer the user's actual question. "
                    + "Correct any false assumptions. "
                    + "Use only the calculated facts. "
                    + "Do not invent or recalculate values. "
                    + "Do not override the engine decision. "
                    + "Cite relevant policy IDs. "
                    + "WITHHOLD refers to commercial card "
                    + "marketing offers, not the business's "
                    + "own marketing expenditure. "
                    + f"Planned purchase: INR {purchase}. "
                    + f"Minimum buffer: INR {reserve}. "
                    + f"Day-one cash: INR "
                    + f"{m['day_one_cash']:.2f}. "
                    + f"Lowest projected cash: INR "
                    + f"{m['minimum_cash']:.2f}. "
                    + f"First negative date: "
                    + f"{m['first_negative_date']}. "
                    + f"Stress-case negative date: "
                    + f"{m['stress_first_negative_date']}."
                )

                with st.spinner(
                    "Retrieving policies and "
                    "analyzing financial evidence..."
                ):

                    result = run_agent(
                        grounded_question,
                        m
                    )

                status = result.get(
                    "status",
                    "Unknown"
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
                        safe_error(
                            result["connection_error"]
                        )
                    )

                # -------------------------
                # COPILOT RESPONSE
                # -------------------------

                st.markdown("### Copilot response")

                with st.container(border=True):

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

                st.divider()

                # -------------------------
                # POLICY EVIDENCE CARDS
                # -------------------------

                st.markdown(
                    "### Supporting policy evidence"
                )

                st.caption(
                    "Retrieved prototype policies, "
                    "not official banking regulations."
                )

                sources = result.get(
                    "sources",
                    []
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

    st.markdown("### Model evaluation")

    st.caption(
        "Forecast benchmarking, structured claim "
        "validation and live Generative AI testing."
    )

    # -------------------------------------
    # FORECAST BENCHMARK
    # -------------------------------------

    st.markdown("#### Forecast performance")

    st.caption(
        "Chronological 30-day holdout on synthetic "
        "data. Baseline: mean of the training period. "
        "Lower MAE indicates better performance."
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
        use_container_width=True,
        hide_index=True
    )

    benchmark_chart = go.Figure()

    benchmark_chart.add_bar(
        x=rows["Target"],
        y=rows["Random forest MAE"],
        name="Random Forest",
        marker_color="#34D399"
    )

    benchmark_chart.add_bar(
        x=rows["Target"],
        y=rows["Baseline MAE"],
        name="Historical mean baseline",
        marker_color="#60A5FA"
    )

    benchmark_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111B2D",
        plot_bgcolor="#111B2D",
        font_color="#CBD5E1",
        barmode="group",
        title="Forecast error comparison",
        yaxis_title="Mean Absolute Error (INR)",
        height=400,
        margin=dict(
            l=30,
            r=30,
            t=65,
            b=30
        ),
        legend=dict(
            orientation="h",
            y=1.05
        )
    )

    benchmark_chart.update_yaxes(
        gridcolor="#26364C"
    )

    st.plotly_chart(
        benchmark_chart,
        use_container_width=True,
        theme=None
    )

    st.divider()

    # -------------------------------------
    # CLAIM VALIDATOR TESTS
    # -------------------------------------

    st.markdown("#### Claim validator tests")

    st.caption(
        "Deterministic tests using injected "
        "financial claim errors."
    )

    validator_results = self_check(m)

    st.dataframe(
        validator_results,
        use_container_width=True
    )

    st.caption(
        "These injected-error tests evaluate "
        "the validator, not the language model."
    )

    st.divider()

    # -------------------------------------
    # BASIC LIVE LLM EVALUATION
    # -------------------------------------

    st.markdown("#### Basic live LLM evaluation")

    st.caption(
        "Tests the consistency of generated "
        "structured financial claims."
    )

    if st.button(
        "Run basic evaluation questions",
        type="primary"
    ):

        try:

            from ai import evaluate_live

            with st.spinner(
                "Running live AI evaluation..."
            ):

                results = evaluate_live(m)

            st.session_state[
                "basic_eval_results"
            ] = results

            st.session_state[
                "basic_eval_scenario"
            ] = dict(m)

        except Exception as error:

            st.error(safe_error(error))

    if "basic_eval_results" in st.session_state:

        results = st.session_state[
            "basic_eval_results"
        ]

        saved_scenario = st.session_state[
            "basic_eval_scenario"
        ]

        st.caption(
            "Results correspond to the scenario "
            "used when the evaluation was run."
        )

        st.write(
            "Evaluated purchase:",
            currency(
                saved_scenario.get(
                    "purchase_amount",
                    0
                )
            ),
            "| Decision:",
            saved_scenario.get("decision")
        )

        results_df = pd.DataFrame(results)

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
                len(passed)
                / len(completed)
            ) * 100

            st.metric(
                "Structured validation pass rate",
                f"{pass_rate:.1f}%"
            )

            st.progress(
                pass_rate / 100
            )

        else:

            st.warning(
                "No live responses evaluated. "
                "Check the LLM connection."
            )

        st.markdown("##### Evaluation details")

        st.dataframe(
            results_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="Download basic evaluation results",
            data=results_df.to_csv(index=False),
            file_name="cashwise_ai_evaluation.csv",
            mime="text/csv"
        )

    st.caption(
        "Structured claim validation does not "
        "establish the factual accuracy of all "
        "generated prose, overall LLM accuracy "
        "or real-world financial suitability."
    )

    # =====================================
    # EXTENDED GENAI EVALUATION
    # =====================================

    render_extended_evaluation(m)


# =========================================
# APPLICATION FOOTER
# =========================================

render_footer()
