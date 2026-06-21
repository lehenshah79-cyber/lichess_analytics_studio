import streamlit as st
import plotly.express as px
from config import USERNAME, ZOOM_FREE_CONFIG

def render(df_raw):
    def get_rating_data(row, user):
        players = row.get('players', {})
        w_id = players.get('white', {}).get('user', {}).get('id')
        b_id = players.get('black', {}).get('user', {}).get('id')
        return players.get('white', {}).get('rating') if w_id == user else (players.get('black', {}).get('rating') if b_id == user else None)

    df_g1 = df_raw.copy()
    df_g1['rating'] = df_g1.apply(lambda r: get_rating_data(r, USERNAME), axis=1)
    df_g1 = df_g1.dropna(subset=['game_datetime', 'rating']).sort_values('game_datetime')
    
    # Render just the graph smoothly
    fig = px.line(df_g1, x='game_datetime', y='rating', title=f"Rating Trend Over Time ({USERNAME})", labels={'game_datetime': 'Date', 'rating': 'Rating'})
    fig.update_traces(line=dict(width=1.2))
    fig.update_layout(dragmode=False)
    st.plotly_chart(fig, use_container_width=True, config=ZOOM_FREE_CONFIG)