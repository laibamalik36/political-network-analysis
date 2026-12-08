
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Political Echo Chamber Analysis",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Political Echo Chamber Analysis")
st.write(
    "Analyzing political polarization and echo chambers "
    "in an online political blog network."
)

# Sidebar
st.sidebar.title("Project Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Network Analysis",
        "Echo Chamber Analysis",
        "Community Detection",
        "Machine Learning"
    ]
)

# Overview
if page == "Overview":
    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Blogs", "1,490")
    col2.metric("Total Connections", "19,025")
    col3.metric("Same Ideology Links", "91.15%")

    st.subheader("Political Blog Distribution")

    col1, col2 = st.columns(2)
    col1.metric("Liberal Blogs", "758")
    col2.metric("Conservative Blogs", "732")

    st.write(
        "This project investigates whether political blogs "
        "prefer connecting with blogs of similar political ideology."
    )

# Network Analysis
elif page == "Network Analysis":
    st.header("Network Analysis")

    st.metric("Total Nodes", "1,490")
    st.metric("Total Directed Edges", "19,025")

    # image_path = "outputs/figures/community_network.png"
    image_path = "outputs/figures/netset_community_network.png"

    if os.path.exists(image_path):
        st.image(image_path, caption="Political Blog Network")

# Echo Chamber Analysis
elif page == "Echo Chamber Analysis":
    st.header("Political Echo Chamber Analysis")

    st.metric("Same Ideology Connections", "17,342")
    st.metric("Cross Ideology Connections", "1,683")

    st.metric("Same Ideology Percentage", "91.15%")
    st.metric("Cross Ideology Percentage", "8.85%")

    image_path = "outputs/figures/political_echo_chamber_results.png"

    if os.path.exists(image_path):
        st.image(image_path)

# Community Detection
# elif page == "Community Detection":
#     st.header("Community Detection")

#     # image_path = "outputs/figures/community_network.png"
#     image_path = "outputs/figures/netset_community_network.png"

#     if os.path.exists(image_path):
#         st.image(image_path, caption="Detected Network Communities")
#     else:
#         st.warning("Community visualization not found.")

# Community Detection
elif page == "Community Detection":
    st.header("Community Detection")

    # Community Statistics
    col1, col2, col3 = st.columns(3)

    col1.metric("Communities Detected", "277")
    col2.metric("Modularity Score", "0.4268")
    col3.metric("Undirected Connections", "16,718")

    # Community Visualization
    image_path = "outputs/figures/netset_community_network.png"

    if os.path.exists(image_path):
        st.image(image_path, caption="NetSet Political Blog Communities")
    else:
        st.warning("Community visualization not found.")



# Machine Learning
elif page == "Machine Learning":
    st.header("Machine Learning Results")

    csv_path = "outputs/results/model_comparison.csv"

    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        st.dataframe(df, use_container_width=True)

        st.subheader("Model Comparison")
        image_path = "outputs/figures/model_comparison.png"

        if os.path.exists(image_path):
            st.image(image_path)

    for filename, title in [
        ("confusion_matrix.png", "Confusion Matrix"),
        ("roc_curve.png", "ROC Curve")
    ]:
        path = "outputs/figures/" + filename

        if os.path.exists(path):
            st.subheader(title)
            st.image(path)

st.sidebar.markdown("---")
st.sidebar.write("Final Year Group Project | BSAI")
