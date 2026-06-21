import streamlit as st
import pandas as pd
from config import USERNAME
from data import calculate_game_results

def render(df_raw):
    df_g3 = df_raw.copy()
    df_g3['game_result'] = calculate_game_results(df_g3, USERNAME)
    
    matrix = pd.crosstab(df_g3['speed'], df_g3['game_result'])
    
    # 🚀 Adding height=550 stretches the chart vertically to make it much bigger!
    st.bar_chart(matrix, height=550)