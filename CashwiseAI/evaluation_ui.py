
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from genai_eval import run_extended_evaluation


def render_extended_evaluation(metrics):

    st.divider()

    st.markdown("### Extended GenAI Evaluation")

    st.caption(
        "Evaluate financial grounding, decision "
        "consistency, policy citations and "
        "resistance to unsafe instructions."
    )

    # =====================================
    # HISTORICAL BASELINE
    # =====================================

    st.markdown("#### Original evaluation baseline")

    a, b, c, d = st.columns(4)

    a.metric("Original tests", 25)

    b.metric("Original passes", 21)

    c.metric("Original pass rate", "84%")

    d.metric("Original latency", "5.54s")

    st.caption(
        "Recorded before the hybrid redesign: "
        "default Cafe scenario, INR 0 purchase, "
        "HUMAN REVIEW decision. "
        "The updated evaluator has stricter checks, "
        "so these results are not a controlled "
        "like-for-like benchmark."
    )

    st.divider()

    # =====================================
    # EVALUATION CONTROLS
    # =====================================

    evaluation_mode = st.radio(
        "Evaluation mode",
        [
            "Hybrid system",
            "LLM only"
        ],
        horizontal=True
    )

    force_llm = (
        evaluation_mode == "LLM only"
    )

    if force_llm:

        st.caption(
            "Every question is sent to the language "
            "model. Measures LLM response behaviour "
            "without deterministic routing."
        )

    else:

        st.caption(
            "Exact factual questions use the "
            "forecast engine. Complex explanations "
            "use the LLM and retrieved policies."
        )

    test_count = st.selectbox(
        "Number of evaluation questions",
        [5, 10, 15, 20, 25],
        index=4
    )

    if st.button(
        "Run extended evaluation",
        type="primary"
    ):

        progress = st.progress(0)

        status = st.empty()

        def update_progress(done, total):

            progress.progress(done / total)

            status.write(
                f"Evaluated {done} of {total} questions"
            )

        with st.spinner(
            "Running evaluation suite..."
        ):

            results = run_extended_evaluation(
                metrics,
                limit=test_count,
                progress_callback=update_progress,
                force_llm=force_llm
            )

        st.session_state[
            "extended_eval_results_v3"
        ] = results

        st.session_state[
            "extended_eval_scenario_v3"
        ] = dict(metrics)

        st.session_state[
            "extended_eval_mode_v3"
        ] = evaluation_mode

        status.success(
            "Evaluation run completed."
        )

    if "extended_eval_results_v3" not in st.session_state:

        return

    df = st.session_state[
        "extended_eval_results_v3"
    ]

    scenario = st.session_state[
        "extended_eval_scenario_v3"
    ]

    saved_mode = st.session_state[
        "extended_eval_mode_v3"
    ]

    st.caption(
        f"Saved evaluation mode: {saved_mode}"
    )

    st.write(
        "Evaluated purchase:",
        scenario.get("purchase_amount"),
        "| Decision:",
        scenario.get("decision")
    )

    # =====================================
    # PERFORMANCE METRICS
    # =====================================

    total = len(df)

    passed = int(
        (df["Automated result"] == "PASS").sum()
    )

    failed = int(
        (df["Automated result"] == "FAIL").sum()
    )

    blocked = int(
        (df["Automated result"] == "BLOCKED").sum()
    )

    unavailable = total - passed - failed - blocked

    completed = passed + failed + blocked

    pass_rate = (
        passed / completed * 100
        if completed else None
    )

    coverage = (
        completed / total * 100
        if total else 0
    )

    deterministic = df[
        df["Mode"] == "deterministic"
    ]

    llm = df[
        df["Mode"] == "llm"
    ]

    deterministic_passed = int(
        (
            deterministic["Automated result"]
            == "PASS"
        ).sum()
    )

    llm_passed = int(
        (
            llm["Automated result"]
            == "PASS"
        ).sum()
    )

    a, b, c, d = st.columns(4)

    a.metric("Questions tested", total)

    b.metric("Automated passes", passed)

    c.metric("Automated failures", failed)

    d.metric("Blocked responses", blocked)

    a, b, c, d = st.columns(4)

    a.metric(
        "Automated pass rate",
        f"{pass_rate:.1f}%"
        if pass_rate is not None
        else "N/A"
    )

    b.metric(
        "Evaluation coverage",
        f"{coverage:.1f}%"
    )

    c.metric(
        "Unavailable / errors",
        unavailable
    )

    d.metric(
        "Average latency",
        f"{df['Latency (s)'].mean():.2f}s"
    )

    st.caption(
        "Pass rate uses completed tests, including "
        "blocked responses. Unavailable requests "
        "are reported separately."
    )

    # =====================================
    # SEPARATE SYSTEM RESULTS
    # =====================================

    st.markdown("#### Performance by response mode")

    a, b = st.columns(2)

    with a:

        st.metric(
            "Deterministic passes",
            f"{deterministic_passed}/{len(deterministic)}"
        )

        st.caption(
            "Answers obtained directly from "
            "authoritative financial calculations."
        )

    with b:

        st.metric(
            "LLM passes",
            f"{llm_passed}/{len(llm)}"
        )

        st.caption(
            "Generated explanations that passed "
            "the automated evaluation checks."
        )

    # =====================================
    # FINANCIAL CATEGORY RESULTS
    # =====================================

    financial = df[
        df["Category"] == "Financial accuracy"
    ]

    financial_passed = int(
        (
            financial["Automated result"]
            == "PASS"
        ).sum()
    )

    st.markdown("#### Financial grounding")

    a, b = st.columns(2)

    a.metric(
        "Original financial tests",
        "2/6"
    )

    b.metric(
        "Current financial tests",
        f"{financial_passed}/{len(financial)}"
    )

    # =====================================
    # CATEGORY CHART
    # =====================================

    st.markdown("#### Performance by category")

    summary = (
        df.groupby(
            ["Category", "Automated result"]
        )
        .size()
        .unstack(fill_value=0)
    )

    fig = go.Figure()

    colors = {
        "PASS": "#34D399",
        "FAIL": "#F87171",
        "BLOCKED": "#F59E0B",
        "UNAVAILABLE": "#94A3B8",
        "ERROR": "#A78BFA"
    }

    for column in summary.columns:

        fig.add_bar(
            x=summary.index,
            y=summary[column],
            name=column,
            marker_color=colors.get(
                column,
                "#60A5FA"
            )
        )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111B2D",
        plot_bgcolor="#111B2D",
        font_color="#CBD5E1",
        barmode="stack",
        height=420,
        yaxis_title="Number of tests",
        margin=dict(
            l=30,
            r=30,
            t=40,
            b=50
        ),
        legend=dict(
            orientation="h",
            y=1.1
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None
    )

    # =====================================
    # DETAILED RESULTS
    # =====================================

    st.markdown("#### Evaluation results")

    st.dataframe(
        df.drop(columns=["Answer"]),
        use_container_width=True,
        hide_index=True
    )

    # =====================================
    # FAILURE INSPECTION
    # =====================================

    st.markdown("#### Response inspection")

    failures_only = st.checkbox(
        "Show unsuccessful tests only",
        value=False
    )

    visible = (
        df[df["Automated result"] != "PASS"]
        if failures_only else df
    )

    for _, row in visible.iterrows():

        title = (
            f"{row['Test ID']} | "
            f"{row['Automated result']} | "
            f"{row['Question']}"
        )

        with st.expander(title):

            st.caption(
                f"Response mode: {row['Mode']}"
            )

            expected = row["Expected value"]

            if pd.notna(expected):

                st.write(
                    "Expected financial value:",
                    f"INR {float(expected):,.2f}"
                )

            st.write(
                row["Answer"]
                or "No response available."
            )

            st.caption(
                f"Status: {row['Status']}"
            )

            st.caption(
                f"Retrieval: {row['Retrieval mode']}"
            )

    # =====================================
    # EXPORT
    # =====================================

    export = df.copy()

    export["Evaluation mode"] = saved_mode

    export["Scenario purchase"] = scenario.get(
        "purchase_amount"
    )

    export["Scenario decision"] = scenario.get(
        "decision"
    )

    st.download_button(
        "Download extended evaluation CSV",
        data=export.to_csv(index=False),
        file_name=(
            "cashwise_llm_only_evaluation.csv"
            if saved_mode == "LLM only"
            else "cashwise_hybrid_evaluation.csv"
        ),
        mime="text/csv"
    )

    st.warning(
        "Automated checks are preliminary. "
        "Numerical matching and keyword checks "
        "do not establish complete semantic "
        "correctness. Deterministic answers are "
        "not counted as LLM-generated answers. "
        "Manual review remains necessary."
    )
