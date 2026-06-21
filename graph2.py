import streamlit as st
import plotly.express as px
from config import ZOOM_FREE_CONFIG

def render(df_raw):
    speeds = sorted(df_raw['speed'].dropna().unique()) if 'speed' in df_raw.columns else ['bullet', 'blitz', 'rapid']
    target_speed = st.selectbox("Select Filter Format (Speed):", options=speeds)
    
    df_filtered = df_raw[df_raw['speed'] == target_speed]
    if not df_filtered.empty:
        counts = df_filtered['status'].value_counts().reset_index()
        counts.columns = ['Status', 'Count']
        
        fig = px.pie(counts, values='Count', names='Status', title=f'{target_speed.capitalize()} Games Breakdown', color_discrete_sequence=px.colors.qualitative.Pastel)
        fig.update_traces(textposition='inside', textinfo='percent+label', textfont=dict(size=10))
        fig.update_layout(dragmode=False)
        
        _, mid_col, _ = st.columns([1, 1.5, 1])
        with mid_col:
            st.plotly_chart(fig, use_container_width=True, config=ZOOM_FREE_CONFIG)