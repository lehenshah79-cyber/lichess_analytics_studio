import streamlit as st
from config import USERNAME
from data import calculate_game_results

def render(df_raw):
    df_g8 = df_raw.copy()
    df_g8['game_result'] = calculate_game_results(df_g8, USERNAME)
    df_g8['opening_name'] = df_g8['opening'].apply(lambda x: x.get('name') if isinstance(x, dict) else "Unknown")
    df_g8['my_color'] = df_g8['players'].apply(lambda x: 'white' if x.get('white', {}).get('user', {}).get('id') == USERNAME else 'black')
    df_g8['my_rating'] = df_g8['players'].apply(lambda p: p.get('white', {}).get('rating') if p.get('white', {}).get('user', {}).get('id') == USERNAME else p.get('black', {}).get('rating'))
    
    df_g8 = df_g8.dropna(subset=['game_datetime', 'my_rating']).sort_values(by='game_datetime').reset_index(drop=True)
    df_g8['rating_change'] = df_g8['my_rating'].diff()
    
    color_choice = st.selectbox("Choose Framework Perspective Color:", options=['black', 'white'], key="g8_color")
    df_color_filtered = df_g8[df_g8['my_color'] == color_choice].copy()
    df_non_wins = df_color_filtered[df_color_filtered['game_result'].isin(['loss', 'draw'])].copy()
    
    if not df_non_wins.empty:
        top_10_openings = df_color_filtered['opening_name'].value_counts().head(10).index
        df_filtered_cost = df_non_wins[df_non_wins['opening_name'].isin(top_10_openings)].copy()
        df_filtered_cost.dropna(subset=['rating_change'], inplace=True)
        
        avg_loss = df_filtered_cost.groupby('opening_name')['rating_change'].mean().abs()
        st.bar_chart(avg_loss)