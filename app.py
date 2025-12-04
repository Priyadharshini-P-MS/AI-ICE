import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

@st.cache_data
def load_data():
    df = pd.read_csv("dataset_500_2015_2025.csv")
    df["Publication Date"] = pd.to_datetime(df["Publication Date"], errors="coerce")
    return df

df = load_data()

st.set_page_config(
    page_title="ICE Chicago Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .article-card {
        background-color: #ffffff;
        border-left: 4px solid #1f77b4;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

st.title("📰 ICE Chicago Immigration News Dashboard")
st.markdown("**500 Articles | 2015-2025 | Real Data | Working URLs**")

# --- Sidebar Filters ---
st.sidebar.header("🔍 Filters")

# Date range filter
min_date = df["Publication Date"].min()
max_date = df["Publication Date"].max()

date_range = st.sidebar.date_input(
    "Publication date range",
    value=(min_date.date(), max_date.date()),
    min_value=min_date.date(),
    max_value=max_date.date(),
)

# Emotion filter
emotions = sorted(df["Emotion Label"].dropna().unique().tolist())
selected_emotions = st.sidebar.multiselect(
    "Emotion Label",
    options=emotions,
    default=emotions,
)

# Theme filter
themes = sorted(df["Thematic Label"].dropna().unique().tolist())
selected_themes = st.sidebar.multiselect(
    "Thematic Label",
    options=themes,
    default=themes,
)

# Source filter
sources = sorted(df["Source"].dropna().unique().tolist())
selected_sources = st.sidebar.multiselect(
    "Source",
    options=sources,
    default=sources,
)

# Apply filters
filtered = df.copy()

if date_range and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        (filtered["Publication Date"].dt.date >= start_date)
        & (filtered["Publication Date"].dt.date <= end_date)
    ]

if selected_emotions:
    filtered = filtered[filtered["Emotion Label"].isin(selected_emotions)]
if selected_themes:
    filtered = filtered[filtered["Thematic Label"].isin(selected_themes)]
if selected_sources:
    filtered = filtered[filtered["Source"].isin(selected_sources)]

# Summary metrics
st.markdown(f"### 📊 Results: **{len(filtered)} Articles** | **{filtered['Source'].nunique()} Sources**")

if not filtered.empty:
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📄 Articles", len(filtered))
    with col2:
        st.metric("🏢 Sources", filtered["Source"].nunique())
    with col3:
        st.metric("❤️ Emotions", filtered["Emotion Label"].nunique())
    with col4:
        st.metric("🏷️ Themes", filtered["Thematic Label"].nunique())

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("❤️ Emotion Distribution")
    emo_counts = filtered["Emotion Label"].value_counts().reset_index()
    emo_counts.columns = ["Emotion Label", "Count"]
    if not emo_counts.empty:
        fig_emo = px.pie(
            emo_counts,
            names="Emotion Label",
            values="Count",
            hole=0.3,
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        st.plotly_chart(fig_emo, use_container_width=True)

with col2:
    st.subheader("🏷️ Theme Distribution")
    theme_counts = filtered["Thematic Label"].value_counts().reset_index()
    theme_counts.columns = ["Thematic Label", "Count"]
    if not theme_counts.empty:
        fig_theme = px.bar(
            theme_counts,
            x="Thematic Label",
            y="Count",
            color="Count",
            color_continuous_scale="Viridis"
        )
        fig_theme.update_layout(xaxis_title="Theme", yaxis_title="Count", showlegend=False)
        st.plotly_chart(fig_theme, use_container_width=True)

st.markdown("---")

# Timeline
st.subheader("📅 Articles Over Time")
if not filtered.empty:
    daily_counts = (
        filtered.groupby(filtered["Publication Date"].dt.date)
        .size()
        .reset_index(name="Count")
    )
    if not daily_counts.empty:
        fig_timeline = px.line(
            daily_counts,
            x="Publication Date",
            y="Count",
            markers=True,
            title="Article Publication Timeline"
        )
        fig_timeline.update_layout(hovermode="x unified")
        st.plotly_chart(fig_timeline, use_container_width=True)

st.markdown("---")

# Articles list
st.subheader("📰 All Articles")

if not filtered.empty:
    st.info(f"Showing all **{len(filtered)} articles** (Click links to read)")

    for idx, (_, row) in enumerate(filtered.iterrows(), 1):
        title = row.get("Title", "")
        source = row.get("Source", "")
        pub_date = row.get("Publication Date", pd.NaT)
        summary = row.get("Summary", "")
        emotion = row.get("Emotion Label", "N/A")
        theme = row.get("Thematic Label", "N/A")
        url = row.get("URL", "")

        date_str = pub_date.date().isoformat() if pd.notna(pub_date) else "N/A"

        st.markdown(f"""
        <div class="article-card">
            <h4>{idx}. {title}</h4>
            <p><small><strong>{source}</strong> • {date_str}</small></p>
            <p><em>Emotion: <strong>{emotion}</strong> | Theme: <strong>{theme}</strong></em></p>
            <p>{summary}</p>
            <a href="{url}" target="_blank">🔗 Read Full Article</a>
        </div>
        """, unsafe_allow_html=True)
else:
    st.warning("❌ No articles match your filters. Try adjusting selections.")
