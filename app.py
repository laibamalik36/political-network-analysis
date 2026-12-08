
import streamlit as st
import pandas as pd
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Political Echo Chamber Analysis",
    page_icon="🌐",
    layout="wide"
)


# # ---------------- CUSTOM STYLE ----------------
# st.markdown("""
# <style>

# /* Main dashboard background and text */
# .stApp {
#     background-color: #0e1628;
#     color: #f1f5f9;
# }

# /* Remove unnecessary top whitespace */
# .block-container {
#     padding-top: 1.2rem !important;
#     padding-bottom: 1.5rem !important;
# }

# /* Sidebar background and spacing */
# [data-testid="stSidebar"] {
#     background-color: #111e33;
# }

# [data-testid="stSidebar"] > div:first-child {
#     padding-top: 0.8rem !important;
# }

# [data-testid="stSidebar"] .block-container {
#     padding-top: 0.5rem !important;
# }

# /* Make all text clearly visible */
# .stApp, .stApp p, .stApp label,
# .stApp li, .stApp span {
#     color: #e2e8f0;
# }

# /* Headings */
# h1 {
#     color: #ffffff !important;
#     font-size: 2.2rem !important;
#     font-weight: 750 !important;
#     margin-top: 0 !important;
#     padding-top: 0 !important;
# }

# h2, h3 {
#     color: #f1f5f9 !important;
#     font-weight: 650 !important;
# }

# /* Paragraphs and normal text */
# .stMarkdown p,
# .stMarkdown li {
#     color: #d0dbea !important;
#     font-size: 15px;
#     line-height: 1.65;
# }

# /* Sidebar text */
# [data-testid="stSidebar"] p,
# [data-testid="stSidebar"] label,
# [data-testid="stSidebar"] span {
#     color: #e2e8f0 !important;
# }

# /* Sidebar title */
# [data-testid="stSidebar"] h1,
# [data-testid="stSidebar"] h2,
# [data-testid="stSidebar"] h3 {
#     color: #ffffff !important;
# }

# /* Navigation radio buttons */
# [data-testid="stRadio"] label {
#     color: #e2e8f0 !important;
#     font-size: 15px !important;
#     font-weight: 500 !important;
# }

# /* Metric cards */
# [data-testid="stMetric"] {
#     background-color: #1b2a41;
#     border: 1px solid #36516f;
#     padding: 18px;
#     border-radius: 12px;
# }

# [data-testid="stMetricLabel"] {
#     color: #b9cce0 !important;
# }

# [data-testid="stMetricValue"] {
#     color: #ffffff !important;
#     font-size: 1.8rem !important;
#     font-weight: 700 !important;
# }

# /* Subtitle */
# .subtitle {
#     color: #b9cce0 !important;
#     font-size: 17px;
#     margin-top: 0;
# }

# /* Dividers */
# hr {
#     border-color: #344861 !important;
# }

# /* Info and warning text */
# [data-testid="stAlert"] p {
#     color: #f1f5f9 !important;
# }

# /* Dataframes */
# [data-testid="stDataFrame"] {
#     border: 1px solid #36516f;
#     border-radius: 10px;
# }

# /* Reduce unnecessary vertical gaps */
# [data-testid="stVerticalBlock"] {
#     gap: 0.8rem;
# }




# /* Remove extra top padding */
# [data-testid="stAppViewBlockContainer"] {
#     padding-top: 0.5rem !important;
# }

# /* Keep Streamlit toolbar and sidebar controls visible */
# [data-testid="stHeader"] {
#     background: #0e1628 !important;
#     height: 2.5rem !important;
# }

# /* Keep Deploy button visible */
# [data-testid="stToolbar"] {
#     visibility: visible !important;
# }

# /* Keep sidebar collapse/expand button visible */
# [data-testid="stSidebarCollapsedControl"] {
#     display: flex !important;
#     visibility: visible !important;
# }

# /* Reduce extra space above dashboard */
# [data-testid="stAppViewBlockContainer"] {
#     padding-top: 0.5rem !important;
# }

# /* Remove unnecessary decoration */
# [data-testid="stDecoration"] {
#     display: none !important;
# }

# </style>
# """, unsafe_allow_html=True)


# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>

/* ===== MAIN THEME ===== */
.stApp {
    background-color: #0e1628;
    color: #f1f5f9;
    # color: #f1f7f5;

}

/* ===== TOP HEADER: KEEP STREAMLIT CONTROLS ===== */
[data-testid="stHeader"] {
    background-color: #0e1628 !important;
    height: 3.2rem !important;
    visibility: visible !important;
}

[data-testid="stToolbar"] {
    visibility: visible !important;
    display: flex !important;
}

[data-testid="stSidebarCollapsedControl"] {
    visibility: visible !important;
    display: flex !important;
}

/* ===== MAIN CONTENT SPACING ===== */
[data-testid="stAppViewBlockContainer"] {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 100% !important;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background-color: #111e33 !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1rem !important;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #e2e8f0 !important;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}

/* ===== MAIN HEADINGS ===== */
.stApp h1 {
    color: #ffffff !important;
    font-size: 2.2rem !important;
    font-weight: 750 !important;
    line-height: 1.3 !important;
    margin-top: 0.2rem !important;
    margin-bottom: 0.5rem !important;
    padding-top: 0 !important;
}

.stApp h2 {
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}

.stApp h3 {
    color: #e2e8f0 !important;
    font-weight: 650 !important;
}

/* ===== NORMAL TEXT ===== */
.stApp p,
.stApp li {
    color: #d0dbea !important;
    font-size: 15px;
    line-height: 1.65;
}

/* Subtitle */
.subtitle {
    color: #b9cce0 !important;
    font-size: 17px;
}

/* ===== METRIC CARDS ===== */
[data-testid="stMetric"] {
    background-color: #1b2a41 !important;
    border: 1px solid #36516f !important;
    padding: 18px !important;
    border-radius: 12px !important;
}

[data-testid="stMetricLabel"] {
    color: #b9cce0 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 1.8rem !important;
    font-weight: 700 !important;
}

/* ===== RADIO NAVIGATION ===== */
[data-testid="stRadio"] label {
    color: #e2e8f0 !important;
    font-size: 15px !important;
}

/* ===== ALERTS ===== */
[data-testid="stAlert"] {
    background-color: #1b2a41 !important;
    border: 1px solid #36516f !important;
}

[data-testid="stAlert"] p {
    color: #f1f5f9 !important;
}

/* ===== DIVIDERS ===== */
hr {
    border-color: #344861 !important;
}

/* ===== DATA TABLES ===== */
[data-testid="stDataFrame"] {
    border: 1px solid #36516f !important;
    border-radius: 10px !important;
}

/* ===== BUTTONS ===== */
.stButton button {
    background-color: #147d83 !important;
    color: #ffffff !important;
    border-radius: 8px !important;
    border: none !important;
}

/* ===== IMAGES ===== */
[data-testid="stImage"] img {
    border-radius: 10px;
}

/* ===== RESPONSIVE TEXT ===== */
@media (max-width: 768px) {
    .stApp h1 {
        font-size: 1.7rem !important;
    }
}

</style>
""", unsafe_allow_html=True)




# ---------------- HELPER FUNCTION ----------------
def show_image(path, caption):
    if os.path.exists(path):
        st.image(path, caption=caption, width="stretch")
    else:
        st.warning(f"Image not found: {path}")


def show_csv(path):
    if os.path.exists(path):
        df = pd.read_csv(path)
        st.dataframe(df, width="stretch")
    else:
        st.warning(f"File not found: {path}")


# ---------------- SIDEBAR ----------------
st.sidebar.title("🌐 Echo Chamber Lab")
st.sidebar.caption("Political Network Analysis")
st.sidebar.divider()

page = st.sidebar.radio(
    "PROJECT NAVIGATION",
    [
        "Overview",
        "Network Analysis",
        "Echo Chamber Analysis",
        "Community Detection",
        "Machine Learning",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.caption("BSAI Group 8 Project")


# ---------------- OVERVIEW ----------------
if page == "Overview":

    st.title("🌐 Political Echo Chamber Analysis")
    st.markdown(
        '<p class="subtitle">Exploring political polarization and '
        'ideological communities in an online blog network.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Blogs", "1,490")
    c2.metric("Directed Links", "19,025")
    c3.metric("Liberal Blogs", "758")
    c4.metric("Conservative Blogs", "732")

    st.divider()

    st.subheader("Key Research Findings")

    c1, c2 = st.columns(2)
    c1.metric("Same-Ideology Connections", "91.15%")
    c2.metric("Cross-Ideology Connections", "8.85%")

    st.info(
        "The network shows a strong tendency for political blogs "
        "to link to blogs with the same political ideology."
    )

    st.subheader("Project Objectives")

    st.markdown("""
    - Analyze connections between political blogs.
    - Measure ideological homophily and cross-ideology links.
    - Detect communities within the network.
    - Apply statistical randomization tests.
    - Predict political ideology using network features.
    """)

    show_image(
        "outputs/figures/political_echo_chamber_results.png",
        "Political Echo Chamber Analysis Results"
    )


# ---------------- NETWORK ANALYSIS ----------------
elif page == "Network Analysis":

    st.title("Network Analysis")
    st.write("Structure and connectivity of the political blog network.")

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Nodes", "1,490")
    c2.metric("Directed Connections", "19,025")
    c3.metric("Undirected Connections", "16,718")

    st.caption(
        "Directed connections represent original hyperlinks. "
        "Undirected connections are used for community detection."
    )

    st.divider()

    st.subheader("Political Network Visualization")

    show_image(
        "outputs/figures/netset_community_network.png",
        "NetSet Political Blogs Network"
    )


# ---------------- ECHO CHAMBER ANALYSIS ----------------
elif page == "Echo Chamber Analysis":

    st.title("Echo Chamber Analysis")
    st.write("Measuring connections within and across political ideologies.")

    c1, c2, c3 = st.columns(3)
    c1.metric("Same-Ideology Links", "17,342")
    c2.metric("Cross-Ideology Links", "1,683")
    c3.metric("Same-Ideology Rate", "91.15%")

    st.divider()

    st.subheader("Statistical Randomization Tests")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("**Random Label Permutation**")
        st.metric("Random Average", "49.98%")
        st.metric("Z-score", "106.09")
        st.metric("Empirical p-value", "0.001")

    with c2:
        st.markdown("**Degree-Preserving Randomization**")
        st.metric("Random Average", "51.14%")
        st.metric("Z-score", "120.33")
        st.metric("Empirical p-value", "0.0099")

    st.divider()

    show_image(
        "outputs/figures/political_echo_chamber_results.png",
        "Observed and Randomized Political Connections"
    )

    st.warning(
        "These results describe hyperlink patterns in a historical "
        "blog network. They do not directly establish individual "
        "beliefs or actual content exposure."
    )


# ---------------- COMMUNITY DETECTION ----------------
elif page == "Community Detection":

    st.title("Community Detection")
    st.write("Identifying groups of closely connected political blogs.")

    c1, c2, c3 = st.columns(3)
    c1.metric("Communities Detected", "277")
    c2.metric("Modularity Score", "0.4268")
    c3.metric("Undirected Connections", "16,718")

    st.divider()

    st.subheader("Louvain Community Network")

    show_image(
        "outputs/figures/netset_community_network.png",
        "Communities detected using the Louvain algorithm"
    )

    st.subheader("Community Data")
    show_csv("data/processed/netset_communities.csv")


# ---------------- MACHINE LEARNING ----------------
elif page == "Machine Learning":

    st.title("Machine Learning")
    st.write("Comparing models for predicting political ideology.")

    st.subheader("Model Performance")

    c1, c2, c3 = st.columns(3)
    c1.metric("Best Model", "Neighbour Vote")
    c2.metric("Accuracy", "86.58%")
    c3.metric("ROC-AUC", "0.948")

    st.divider()

    st.subheader("Model Comparison")

    show_csv("outputs/results/model_comparison.csv")

    show_image(
        "outputs/figures/model_comparison.png",
        "Comparison of Machine Learning Models"
    )

    st.divider()

    st.subheader("Model Evaluation")

    c1, c2 = st.columns(2)

    with c1:
        show_image(
            "outputs/figures/confusion_matrix.png",
            "Neighbour Vote Confusion Matrix"
        )

    with c2:
        show_image(
            "outputs/figures/roc_curve.png",
            "Neighbour Vote ROC Curve"
        )

    st.info(
        "Neighbour Vote uses the political labels of training neighbours. "
        "Its performance reflects the strong homophily in this network. "
        "Some test blogs without training neighbours use a majority-class fallback."
    )


# ---------------- ABOUT PROJECT ----------------
elif page == "About Project":

    st.title("About the Project")

    st.subheader("Research Problem")

    st.write(
        "Political echo chambers occur when online networks show "
        "stronger connections among ideologically similar sources "
        "than across different ideological groups."
    )

    st.subheader("Dataset")

    st.write("""
    This project uses the NetSet Political Blogs dataset, containing:
    - 1,490 political blogs
    - 19,025 directed hyperlinks
    - 758 Liberal blogs
    - 732 Conservative blogs
    """)

    st.subheader("Methodology")

    st.markdown("""
    1. Data loading and preprocessing
    2. Network construction and analysis
    3. Political ideology mapping
    4. Echo chamber measurement
    5. Statistical randomization tests
    6. Louvain community detection
    7. Feature engineering
    8. Machine learning model comparison
    """)

    st.subheader("Limitations")

    st.markdown("""
    - The dataset represents a historical political blog network.
    - Hyperlinks do not prove that users read or agreed with linked content.
    - Network-based predictions should not be interpreted as certainty
      about an individual blog's ideology.
    """)

    st.success("Project dashboard is running locally.")
