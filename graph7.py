import streamlit as st
import pandas as pd
from config import USERNAME
from data import calculate_game_results

def render(df_raw):
    df_g7 = df_raw.copy()
    df_g7['opponent_name'] = df_g7['players'].apply(lambda p: p.get('black', {}).get('user', {}).get('name', 'Unknown') if p.get('white', {}).get('user', {}).get('id') == USERNAME else p.get('white', {}).get('user', {}).get('name', 'Unknown'))
    df_g7['game_result'] = calculate_game_results(df_g7, USERNAME)
    
    record = df_g7.groupby(["opponent_name", "game_result"]).size().unstack(fill_value=0)
    record['total'] = record.sum(axis=1)
    record = record[record['total'] >= 2].sort_values(by='total', ascending=False).head(15)
    record = record.drop(columns=['total'])
    
    st.bar_chart(record)