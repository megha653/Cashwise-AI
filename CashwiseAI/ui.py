
import streamlit as st


# =========================================
# PREMIUM FINTECH THEME
# =========================================

def apply_theme():

    st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --background: #0B1120;
    --surface: #111B2D;
    --surface-light: #172338;
    --border: #26364C;
    --primary: #34D399;
    --text: #F1F5F9;
    --muted: #94A3B8;
}

/* MAIN APPLICATION */

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', Arial, sans-serif;
}

.block-container {
    max-width: 1500px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Manrope', Arial, sans-serif !important;
    color: #F1F5F9 !important;
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}

p {
    line-height: 1.7;
}

[data-testid="stCaptionContainer"] p {
    color: #94A3B8 !important;
    font-size: 12px;
}

/* APPLICATION HEADER */

[data-testid="stHeader"] {
    background: #0B1120;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #111B2D;
    border-right: 1px solid #26364C;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4 {
    color: #F1F5F9 !important;
}

[data-testid="stSidebar"] label {
    color: #CBD5E1 !important;
    font-size: 13px !important;
    font-weight: 500;
}

/* FINANCIAL METRIC CARDS */

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #142238 0%,
        #111B2D 100%
    );
    border: 1px solid #26364C;
    border-radius: 14px;
    padding: 22px;
    min-height: 115px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.12);
}

[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
    font-size: 12px !important;
}

[data-testid="stMetricLabel"] p {
    color: #94A3B8 !important;
}

[data-testid="stMetricValue"] {
    color: #F1F5F9 !important;
    font-family: 'Manrope', Arial, sans-serif;
    font-size: clamp(22px, 2.1vw, 32px);
    font-weight: 700;
    letter-spacing: -1px;
}

/* NAVIGATION TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #26364C;
    padding-bottom: 8px;
}

.stTabs [data-baseweb="tab"] {
    background-color: #111B2D;
    color: #94A3B8;
    border-radius: 9px;
    padding: 10px 22px;
    height: 48px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: #15382F !important;
    color: #34D399 !important;
}

.stTabs [aria-selected="true"] p {
    color: #34D399 !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: #34D399;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    border: 1px solid #34445B;
    background: #172338;
    color: #E2E8F0;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border-color: #34D399;
    color: #34D399;
}

button[kind="primary"],
button[data-testid="stBaseButton-primary"] {
    background: #34D399 !important;
    border: 1px solid #34D399 !important;
    color: #052E23 !important;
    font-weight: 700 !important;
}

button[kind="primary"] p,
button[data-testid="stBaseButton-primary"] p {
    color: #052E23 !important;
}

button[kind="primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover {
    background: #6EE7B7 !important;
}

/* FORM INPUTS */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #0D1728 !important;
    color: #F1F5F9 !important;
    border-radius: 8px;
}

.stTextArea textarea {
    line-height: 1.6;
    padding: 12px;
}

[data-baseweb="select"] > div {
    background-color: #0D1728;
    color: #F1F5F9;
    border-color: #26364C;
}

/* EVIDENCE AND RESPONSE CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #26364C !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] {
    background-color: #111B2D;
    border: 1px solid #26364C;
    border-radius: 10px;
}

/* CHARTS AND TABLES */

[data-testid="stPlotlyChart"] {
    background-color: #111B2D;
    border: 1px solid #26364C;
    border-radius: 15px;
    padding: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #26364C;
    border-radius: 10px;
    overflow: hidden;
}

hr {
    border-color: #26364C !important;
}

/* CASHWISE BRAND HEADER */

.cw-header {
    padding: 18px 0 28px 0;
    margin-bottom: 20px;
    border-bottom: 1px solid #26364C;
}

.cw-eyebrow {
    color: #34D399;
    font-family: 'DM Sans', Arial, sans-serif;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
    margin-bottom: 14px;
}

.cw-brand {
    font-family: 'Manrope', Arial, sans-serif;
    font-size: 52px;
    font-weight: 800;
    letter-spacing: -3px;
    color: #F1F5F9;
    line-height: 1.1;
}

.cw-dot {
    color: #34D399;
}

.cw-subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-top: 12px;
    line-height: 1.7;
}

.cw-tag {
    display: inline-block;
    background: #15382F;
    border: 1px solid #235746;
    color: #6EE7B7;
    border-radius: 6px;
    font-size: 10px;
    padding: 6px 11px;
    margin-top: 16px;
    margin-right: 6px;
    letter-spacing: 1px;
    font-weight: 600;
}

/* FOOTER */

.cw-footer {
    border-top: 1px solid #26364C;
    margin-top: 40px;
    padding-top: 20px;
    color: #94A3B8;
    font-size: 12px;
    letter-spacing: 0.5px;
    line-height: 1.8;
}

.cw-footer-brand {
    color: #34D399;
    font-weight: 700;
}

/* RESPONSIVE DESIGN */

@media (max-width: 768px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .cw-brand {
        font-size: 38px;
    }

    .cw-eyebrow {
        font-size: 9px;
        letter-spacing: 2px;
    }

    [data-testid="stMetric"] {
        padding: 15px;
    }

    .stTabs [data-baseweb="tab"] {
        padding: 8px 12px;
    }
}

</style>
""")


# =========================================
# APPLICATION BRAND HEADER
# =========================================

def render_header():

    st.html("""
<div class="cw-header">

    <div class="cw-eyebrow">
        FINANCIAL INTELLIGENCE / WORKSPACE
    </div>

    <div class="cw-brand">
        cashwise<span class="cw-dot">.</span>
    </div>

    <div class="cw-subtitle">
        Predict cash flow. Understand risk.
        Make responsible decisions.
    </div>

    <span class="cw-tag">AI-POWERED</span>

    <span class="cw-tag">RESEARCH PROTOTYPE</span>

    <span class="cw-tag">SYNTHETIC DATA</span>

</div>
""")


# =========================================
# PROFESSIONAL FINANCIAL CHARTS
# =========================================

def style_chart(fig):

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#111B2D",

        plot_bgcolor="#111B2D",

        font=dict(
            family="DM Sans, Arial",
            color="#CBD5E1",
            size=12
        ),

        colorway=[
            "#34D399",
            "#F59E0B",
            "#60A5FA",
            "#A78BFA"
        ],

        title_font=dict(
            size=20,
            color="#F1F5F9"
        ),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            bgcolor="rgba(0,0,0,0)"
        ),

        margin=dict(
            l=30,
            r=30,
            t=100,
            b=40
        ),

        hoverlabel=dict(
            bgcolor="#172338",
            font_color="#F1F5F9",
            bordercolor="#34445B"
        ),

        height=460

    )

    fig.update_xaxes(
        gridcolor="#26364C",
        linecolor="#26364C",
        zeroline=False,
        tickfont=dict(
            color="#94A3B8"
        )
    )

    fig.update_yaxes(
        gridcolor="#26364C",
        linecolor="#26364C",
        zeroline=False,
        tickprefix="₹",
        tickformat=",.0f",
        tickfont=dict(
            color="#94A3B8"
        )
    )

    for trace in fig.data:

        if getattr(trace, "mode", None) == "lines":

            if "decline" in str(trace.name).lower():

                trace.update(
                    line=dict(
                        color="#F59E0B",
                        dash="dash",
                        width=2.5
                    )
                )

            else:

                trace.update(
                    line=dict(
                        color="#34D399",
                        width=3
                    )
                )

    return fig


# =========================================
# APPLICATION FOOTER
# =========================================

def render_footer():

    st.html("""
<div class="cw-footer">

    <span class="cw-footer-brand">
        CASHWISE AI
    </span>

    &nbsp; / &nbsp;

    FINANCIAL DECISION-SUPPORT PROTOTYPE

    <br><br>

    Synthetic business data.
    Estimated financial forecasts.
    No automated credit approval.

    <br>

    Built with Machine Learning,
    Generative AI and Responsible AI principles.

</div>
""")
