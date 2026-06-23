import os
import streamlit as st

from config import FILE_NAME
from data import load_and_preprocess_base_data

import graph1, graph2, graph3, graph4, graph5, graph6, graph7, graph8, graph9, graph10

st.set_page_config(
    page_title="Lichess Analytics Studio",
    layout="wide",
    initial_sidebar_state="expanded" )

st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.block-container{
    padding-top:1rem;
    max-width:95%;}

.big-title{    text-align:center;
    font-size:3rem;
    font-weight:700;
    margin-bottom:0;  }

.subtitle{    text-align:center;
    color:gray;
    margin-bottom:30px;
}

/* Tabs styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    height: 50px;
    border-radius: 10px;
    padding-left: 18px;
    padding-right: 18px;
    font-size: 15px;
}

/* Graph spacing */
.element-container {
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

if not os.path.exists(FILE_NAME):
    st.error(f"Could not find '{FILE_NAME}'")
    st.stop()

# Load the data once globally
df_raw = load_and_preprocess_base_data(FILE_NAME)


# --- RENDER REUSABLE BANNER & METRICS ---
def render_header_and_metrics():
    st.markdown('<p class="big-title">Lichess Analytics Studio</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Interactive insights from my Lichess games</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Games Played", f"{len(df_raw):,}")

    with col2:
        if "game_datetime" in df_raw.columns:
            st.metric(
                "First Recorded Game",
                df_raw["game_datetime"].min().strftime("%Y")
                if not df_raw["game_datetime"].isna().all()
                else "-"
            )
        else:
            st.metric("First Recorded Game", "-")

    with col3:
        if "game_datetime" in df_raw.columns:
            st.metric(
                "Latest Recorded Game",
                df_raw["game_datetime"].max().strftime("%Y")
                if not df_raw["game_datetime"].isna().all()
                else "-"
            )
        else:
            st.metric("Latest Recorded Game", "-")
            
    st.divider()


# --- PAGE 1 FUNCTION ---
def overview_trends_page():
    render_header_and_metrics()
    
    # Left with 5 relevant tabs for high-level overview
    tabs = st.tabs([
        " Rating Journey",
        " Game Endings",
        " Time Controls",
        " Rating Advantage",
        " Game Duration"
    ])
    
    with tabs[0]:
        st.subheader("Rating Journey")
        graph1.render(df_raw)

    with tabs[1]:
        st.subheader(" Game Endings")
        graph2.render(df_raw)

    with tabs[2]:
        st.subheader(" Time Controls")
        graph3.render(df_raw)

    with tabs[3]:
        st.subheader(" Rating Advantage")
        graph4.render(df_raw)

    with tabs[4]:
        st.subheader("Game Duration")
        graph5.render(df_raw)


# --- PAGE 2 FUNCTION ---
def strategy_deep_dive_page():
    render_header_and_metrics()
    
    # Left with 5 relevant tabs for strategic insights
    tabs = st.tabs([
        " Openings",
        " Opponents",
        " Blunders",
        " Heatmap",
        " Activity"
    ])
    
    with tabs[0]:
        st.subheader(" Opening Repertoire")
        graph6.render(df_raw)

    with tabs[1]:
        st.subheader(" Opponent Records")
        graph7.render(df_raw)

    with tabs[2]:
        st.subheader("Blunder Analysis")
        graph8.render(df_raw)

    with tabs[3]:
        st.subheader("Playing Heatmap")
        graph9.render(df_raw)

    with tabs[4]:
        st.subheader(" Activity Tracker")
        graph10.render(df_raw)


# --- MULTI-PAGE NAVIGATION SETUP ---
page_1 = st.Page(overview_trends_page, title="Overview & Trends", icon="📊")
page_2 = st.Page(strategy_deep_dive_page, title="Strategy & Deep Dive", icon="🧠")

# Build the sidebar navigation router
pg = st.navigation([page_1, page_2])
pg.run()
with tabs[9]:
    st.subheader(" Activity Tracker")
    graph10.render(df_raw)
