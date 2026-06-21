import streamlit as st
import plotly.express as px
from config import USERNAME, ZOOM_FREE_CONFIG
from data import calculate_game_results

def render(df_raw):
    speeds = sorted(df_raw['speed'].dropna().unique()) if 'speed' in df_raw.columns else ['blitz', 'bullet', 'rapid']
    target_speed = st.selectbox("Filter Game Speed Category:", options=speeds, index=speeds.index('blitz') if 'blitz' in speeds else 0)
    
    df_speed = df_raw[df_raw['speed'] == target_speed].copy()
    if not df_speed.empty and 'moves' in df_speed.columns:
        df_speed['my_rating'] = df_speed['players'].apply(lambda x: x.get('white', {}).get('rating') if x.get('white', {}).get('user', {}).get('id') == USERNAME else x.get('black', {}).get('rating', 0))
        df_speed['opponent_rating'] = df_speed['players'].apply(lambda x: x.get('black', {}).get('rating') if x.get('white', {}).get('user', {}).get('id') == USERNAME else x.get('white', {}).get('rating', 0))
        df_speed['move_count'] = df_speed['moves'].str.split().str.len()
        df_speed['rating_diff'] = df_speed['my_rating'] - df_speed['opponent_rating']
        df_speed['my_result'] = calculate_game_results(df_speed, USERNAME).str.capitalize()
        
        fig = px.scatter(df_speed, x='rating_diff', y='move_count', color='my_result', color_discrete_map={'Win': '#2ecc71', 'Loss': '#e74c3c', 'Draw': '#95a5a6'}, opacity=0.7, title=f'{target_speed.capitalize()} Games: Game Length vs. Rating Advantage', labels={'rating_diff': 'Rating Difference (Positive = Your Advantage)', 'move_count': 'Total Moves in Game'})
        fig.add_vline(x=0, line_dash="dash", line_color="black", opacity=0.5)
        fig.update_layout(dragmode=False)
        st.plotly_chart(fig, use_container_width=True, config=ZOOM_FREE_CONFIG)
    else:
        st.warning("Insufficient structural data to display scatter matrix.")