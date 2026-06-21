import streamlit as st
import pandas as pd

def render(df_raw):
    speeds = sorted(df_raw['speed'].dropna().unique()) if 'speed' in df_raw.columns else ['rapid', 'blitz', 'bullet']
    target_speed = st.selectbox("Select Target Format:", options=speeds)
    
    df_filtered = df_raw[df_raw['speed'] == target_speed].copy()
    if 'moves' in df_filtered.columns:
        df_filtered['move_count'] = df_filtered['moves'].str.split().str.len()
        
        # 📦 1. Define range brackets (0 to 180, skipping by 6 moves per block)
        bins = list(range(0, 186, 6))
        # Create cleaner looking labels for the X-axis
        labels = [f"{bins[i]}" for i in range(len(bins)-1)]
        
        # 📊 2. Group individual move counts into those brackets
        df_filtered['move_bins'] = pd.cut(df_filtered['move_count'], bins=bins, labels=labels, include_lowest=True)
        bin_counts = df_filtered['move_bins'].value_counts().sort_index()
        
        # 🎨 3. Display with st.bar_chart using a beautiful purple hex code and more height
        st.bar_chart(bin_counts, color="#9b4dca", height=550)
    else:
        st.warning("No moves data available.")