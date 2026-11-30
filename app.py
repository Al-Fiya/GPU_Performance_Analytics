import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="GPU Performance Analytics",
    page_icon="📊",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data/processed/eda/desktop_gpu_timing_anomaly_final.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)

    data["GPU_Generation"] = np.where(
        data["GPU_Model"].str.startswith("RTX 4"),
        "RTX 40 Series",
        "RTX 50 Series"
    )

    return data

df = load_data()

DARK = "#111315"
CARD = "#202326"
SILVER = "#BFC5CC"
WHITE = "#FFFFFF"

st.markdown("""
<style>
.stApp {
    background-color: #111315;
    color: #FFFFFF;
}
h1, h2, h3, h4, p, label, span {
    color: #FFFFFF;
}
[data-testid="stMetric"] {
    background: #202326;
    border: 1px solid #555B62;
    padding: 18px;
    border-radius: 10px;
}
[data-testid="stMetricLabel"] {
    color: #BFC5CC;
}
[data-testid="stMetricValue"] {
    color: #FFFFFF;
}
[data-testid="stExpander"] {
    background: #202326;
    border: 1px solid #555B62;
    border-radius: 10px;
}
.stTabs [data-baseweb="tab"] {
    color: #BFC5CC;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    color: #FFFFFF;
}
div[data-baseweb="select"] {
    background-color: #202326;
}
.stButton button {
    background-color: #BFC5CC;
    color: #111315;
    border-radius: 7px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

CHART_LAYOUT = {
    "template": "plotly_dark",
    "paper_bgcolor": CARD,
    "plot_bgcolor": CARD,
    "font": {"color": WHITE},
    "title_font": {"color": WHITE, "size": 19},
    "xaxis": {"gridcolor": "#454B51"},
    "yaxis": {"gridcolor": "#454B51"},
    "margin": {"l": 20, "r": 20, "t": 65, "b": 30}
}

st.title("GPU Performance Analytics")

st.markdown(
    "NVIDIA RTX 40 & 50 Series | GPU Performance Analysis"
)

st.caption(
    "Explore rendering throughput, memory usage, scene differences "
    "and timing anomalies."
)

st.divider()

# Dashboard filters

st.subheader("Dashboard Filters")

with st.expander("Customise your analysis", expanded=True):

    f1, f2, f3 = st.columns(3)

    with f1:
        selected_generation = st.selectbox(
            "GPU Generation",
            ["All Generations", "RTX 40 Series", "RTX 50 Series"]
        )

    available_models = sorted(
        df[
            df["GPU_Generation"].isin(
                ["RTX 40 Series", "RTX 50 Series"]
                if selected_generation == "All Generations"
                else [selected_generation]
            )
        ]["GPU_Model"].unique()
    )

    with f2:
        selected_gpus = st.multiselect(
            "GPU Models",
            available_models,
            default=[],
            placeholder="Search and select GPU models"
        )

    with f3:
        selected_scenes = st.multiselect(
            "Benchmark Scenes",
            sorted(df["Scene"].unique()),
            default=[],
            placeholder="Select benchmark scenes"
        )

filtered = df.copy()

if selected_generation != "All Generations":
    filtered = filtered[
        filtered["GPU_Generation"] == selected_generation
    ]

if selected_gpus:
    filtered = filtered[
        filtered["GPU_Model"].isin(selected_gpus)
    ]

if selected_scenes:
    filtered = filtered[
        filtered["Scene"].isin(selected_scenes)
    ]

st.caption(
    f"Showing {len(filtered):,} benchmark entries | "
    f"{filtered['GPU_Model'].nunique()} GPU models"
)

if filtered.empty:
    st.warning("No benchmark entries match the selected filters.")
    st.stop()

# Analytics tabs

overview, gpu_tab, scene_tab, generation_tab, anomaly_tab = st.tabs([
    "Overview",
    "GPU Comparison",
    "Scene Analysis",
    "Generation Analysis",
    "Timing Anomalies"
])

with overview:

    st.subheader("Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Benchmark Entries", f"{len(filtered):,}")
    c2.metric("GPU Models", filtered["GPU_Model"].nunique())
    c3.metric(
        "Median Throughput",
        f"{filtered['Samples_Per_Minute'].median():,.1f}"
    )
    c4.metric(
        "Median Peak Memory",
        f"{filtered['Device_Peak_Memory'].median():,.1f}"
    )

    st.divider()
    st.subheader("GPU Performance Ranking")

    ranking = (
        filtered.groupby("GPU_Model", as_index=False)
        .agg(
            Benchmark_Entries=("Samples_Per_Minute", "size"),
            Median_Throughput=("Samples_Per_Minute", "median"),
            Median_Peak_Memory=("Device_Peak_Memory", "median")
        )
        .sort_values("Median_Throughput", ascending=False)
    )

    fig = px.bar(
        ranking.sort_values("Median_Throughput"),
        x="Median_Throughput",
        y="GPU_Model",
        orientation="h",
        color="Median_Throughput",
        color_continuous_scale=["#737B84", "#FFFFFF"],
        hover_data=["Benchmark_Entries", "Median_Peak_Memory"],
        title="GPU Ranking by Median Rendering Throughput",
        labels={"Median_Throughput": "Samples per Minute"}
    )

    fig.update_layout(**CHART_LAYOUT, height=550)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Performance Summary")

    st.dataframe(
        ranking,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Median_Throughput": st.column_config.NumberColumn(
                "Median Throughput", format="%.2f"
            ),
            "Median_Peak_Memory": st.column_config.NumberColumn(
                "Median Peak Memory", format="%.2f"
            )
        }
    )

with gpu_tab:

    st.subheader("GPU Comparison")

    left, right = st.columns(2)

    gpu_summary = (
        filtered.groupby("GPU_Model", as_index=False)
        .agg(
            Median_Throughput=("Samples_Per_Minute", "median"),
            Median_Peak_Memory=("Device_Peak_Memory", "median")
        )
    )

    with left:

        fig = px.bar(
            gpu_summary.sort_values("Median_Throughput"),
            x="Median_Throughput",
            y="GPU_Model",
            orientation="h",
            color="Median_Throughput",
            color_continuous_scale=["#737B84", "#FFFFFF"],
            title="Median Rendering Throughput",
            labels={"Median_Throughput": "Samples per Minute"}
        )

        fig.update_layout(**CHART_LAYOUT, height=550)
        st.plotly_chart(fig, use_container_width=True)

    with right:

        fig = px.bar(
            gpu_summary.sort_values("Median_Peak_Memory"),
            x="Median_Peak_Memory",
            y="GPU_Model",
            orientation="h",
            color="Median_Peak_Memory",
            color_continuous_scale=["#737B84", "#FFFFFF"],
            title="Median Device Peak Memory",
            labels={"Median_Peak_Memory": "Reported Peak Memory"}
        )

        fig.update_layout(**CHART_LAYOUT, height=550)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Throughput and Memory Relationship")

    relationship = (
        filtered.groupby(["GPU_Model", "Scene"], as_index=False)
        .agg(
            Median_Throughput=("Samples_Per_Minute", "median"),
            Median_Peak_Memory=("Device_Peak_Memory", "median")
        )
    )

    fig = px.scatter(
        relationship,
        x="Median_Peak_Memory",
        y="Median_Throughput",
        color="GPU_Model",
        symbol="Scene",
        hover_name="GPU_Model",
        title="Median Throughput vs Median Peak Memory",
        labels={
            "Median_Peak_Memory": "Reported Peak Memory",
            "Median_Throughput": "Samples per Minute"
        }
    )

    fig.update_layout(**CHART_LAYOUT, height=500)
    st.plotly_chart(fig, use_container_width=True)

with scene_tab:

    st.subheader("Scene Performance Analysis")

    scene_summary = (
        filtered.groupby(["Scene", "GPU_Model"], as_index=False)
        ["Samples_Per_Minute"].median()
    )

    fig = px.bar(
        scene_summary,
        x="Scene",
        y="Samples_Per_Minute",
        color="GPU_Model",
        barmode="group",
        title="GPU Throughput Across Benchmark Scenes",
        labels={"Samples_Per_Minute": "Median Samples per Minute"}
    )

    fig.update_layout(**CHART_LAYOUT, height=550)
    st.plotly_chart(fig, use_container_width=True)

    scene_medians = (
        filtered.groupby("Scene", as_index=False)
        .agg(
            Benchmark_Entries=("Samples_Per_Minute", "size"),
            Median_Throughput=("Samples_Per_Minute", "median"),
            Median_Peak_Memory=("Device_Peak_Memory", "median")
        )
    )

    st.subheader("Scene Summary")

    st.dataframe(
        scene_medians,
        use_container_width=True,
        hide_index=True
    )

with generation_tab:

    st.subheader("RTX 40 Series vs RTX 50 Series")

    generation_summary = (
        filtered.groupby(["GPU_Generation", "Scene"], as_index=False)
        ["Samples_Per_Minute"].median()
    )

    fig = px.bar(
        generation_summary,
        x="Scene",
        y="Samples_Per_Minute",
        color="GPU_Generation",
        barmode="group",
        color_discrete_map={
            "RTX 40 Series": "#AEB4BC",
            "RTX 50 Series": "#FFFFFF"
        },
        title="Median Rendering Throughput by Generation",
        labels={"Samples_Per_Minute": "Samples per Minute"}
    )

    fig.update_layout(**CHART_LAYOUT, height=500)
    st.plotly_chart(fig, use_container_width=True)

    generation_table = (
        filtered.groupby("GPU_Generation", as_index=False)
        .agg(
            Benchmark_Entries=("Samples_Per_Minute", "size"),
            Median_Throughput=("Samples_Per_Minute", "median"),
            Median_Peak_Memory=("Device_Peak_Memory", "median")
        )
    )

    st.dataframe(
        generation_table,
        use_container_width=True,
        hide_index=True
    )

with anomaly_tab:

    st.subheader("Timing Anomaly Analysis")

    anomaly_summary = (
        filtered["Timing_Anomaly_Type"]
        .value_counts()
        .rename_axis("Anomaly_Type")
        .reset_index(name="Benchmark_Entries")
    )

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            anomaly_summary,
            names="Anomaly_Type",
            values="Benchmark_Entries",
            hole=0.55,
            title="Timing Anomaly Composition",
            color_discrete_sequence=["#FFFFFF", "#AEB4BC", "#737B84"]
        )

        fig.update_layout(**CHART_LAYOUT, height=430)
        st.plotly_chart(fig, use_container_width=True)

    with right:

        fig = px.bar(
            anomaly_summary,
            x="Anomaly_Type",
            y="Benchmark_Entries",
            color="Anomaly_Type",
            title="Anomaly Category Counts",
            color_discrete_sequence=["#FFFFFF", "#AEB4BC", "#737B84"]
        )

        fig.update_layout(**CHART_LAYOUT, height=430)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Anomaly Summary")

    st.dataframe(
        anomaly_summary,
        use_container_width=True,
        hide_index=True
    )

st.divider()

st.caption(
    "Results describe the benchmark conditions represented in the dataset. "
    "They should not be interpreted as direct measurements of AI training or inference. "
    "Peak memory is shown in the dataset's reported units."
)
