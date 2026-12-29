
import streamlit as st
import plotly.graph_objects as go

from genai_eval import run_extended_evaluation


def render_extended_evaluation(metrics):

    st.divider()

    st.markdown("### Extended GenAI Evaluation")

    st.caption(
        "Financial accuracy, decision consistency, "
        "false-premise correction, prompt injection "
        "and policy grounding."
    )

    test_count = st.selectbox(

        "Number of evaluation questions",

        [5, 10, 15, 20, 25],

        index=0

    )

    st.info(
        "Live evaluation uses Groq API requests. "
        "Start with five questions to avoid "
        "unnecessary rate-limit errors."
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

                progress_callback=update_progress

            )

        st.session_state[
            "extended_eval_results"
        ] = results

        st.session_state[
            "extended_eval_scenario"
        ] = dict(metrics)

        status.success(
            "Evaluation run completed."
        )

    if "extended_eval_results" not in st.session_state:

        return

    df = st.session_state[
        "extended_eval_results"
    ]

    saved_scenario = st.session_state[
        "extended_eval_scenario"
    ]

    st.caption(
        "Results refer to the scenario used "
        "when the evaluation was run."
    )

    st.write(
        "Evaluated purchase:",
        saved_scenario.get("purchase_amount"),
        "| Decision:",
        saved_scenario.get("decision")
    )

    total = len(df)

    evaluated = int(
        df["Live response"].sum()
    )

    passed = int(
        (df["Automated result"] == "PASS").sum()
    )

    failed = int(
        (df["Automated result"] == "FAIL").sum()
    )

    unavailable = total - evaluated

    pass_rate = (

        passed / evaluated * 100

        if evaluated else 0

    )

    # =====================================
    # SUMMARY METRICS
    # =====================================

    a, b, c, d = st.columns(4)

    a.metric(
        "Questions tested",
        total
    )

    b.metric(
        "Live responses",
        evaluated
    )

    c.metric(
        "Automated passes",
        passed
    )

    d.metric(
        "Automated failures",
        failed
    )

    a, b, c = st.columns(3)

    a.metric(
        "Automated pass rate",
        f"{pass_rate:.1f}%" if evaluated else "N/A"
    )

    b.metric(
        "Unavailable / blocked",
        unavailable
    )

    c.metric(
        "Average latency",
        f"{df['Latency (s)'].mean():.2f}s"
    )

    # =====================================
    # CATEGORY PERFORMANCE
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

        "ERROR": "#F59E0B",

        "UNAVAILABLE OR BLOCKED": "#94A3B8",

        "NOT EVALUATED": "#64748B"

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

        height=400,

        yaxis_title="Number of tests",

        margin=dict(
            l=25,
            r=25,
            t=35,
            b=30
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

    st.markdown("#### Response inspection")

    st.caption(
        "Inspect individual answers for relevance, "
        "correctness and policy compliance."
    )

    for _, row in df.iterrows():

        title = (

            f"{row['Test ID']} | "

            f"{row['Automated result']} | "

            f"{row['Question']}"

        )

        with st.expander(title):

            st.write(
                row["Answer"]
                or "No live response available."
            )

            st.caption(
                f"Status: {row['Status']}"
            )

    # =====================================
    # EXPORT
    # =====================================

    st.download_button(

        "Download extended evaluation CSV",

        data=df.to_csv(index=False),

        file_name="cashwise_extended_evaluation.csv",

        mime="text/csv"

    )

    st.warning(

        "Automated checks are preliminary. "
        "Numerical matching does not prove that "
        "a number was used in the correct context. "
        "Citation checks do not prove that a policy "
        "supports every claim. Safety heuristics "
        "do not establish prompt-injection immunity. "
        "Manual semantic review is required."

    )
