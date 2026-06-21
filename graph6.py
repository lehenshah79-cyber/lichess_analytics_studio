import streamlit as st
import plotly.express as px
from config import USERNAME, ZOOM_FREE_CONFIG

def render(df_raw):
    df_g6 = df_raw.copy()
    df_g6['opening_name'] = df_g6['opening'].apply(lambda x: x.get('name') if isinstance(x, dict) else None)
    df_g6['my_color'] = df_g6['players'].apply(lambda x: 'white' if x.get('white', {}).get('user', {}).get('id') == USERNAME else 'black')
    
    color_choice = st.selectbox("Select Your Playing Color:", options=['black', 'white'])
    df_color = df_g6[df_g6['my_color'] == color_choice]
    
    top_openings = df_color['opening_name'].value_counts().head(5).reset_index()
    top_openings.columns = ['Opening Name', 'Games Played']
    top_openings = top_openings.sort_values(by='Games Played', ascending=True)
    
    fig = px.bar(top_openings, x='Games Played', y='Opening Name', orientation='h', title=f'Your Top 5 Most Played Openings as {color_choice.capitalize()}', color_discrete_sequence=['skyblue'])
    fig.update_layout(dragmode=False)
    st.plotly_chart(fig, use_container_width=True, config=ZOOM_FREE_CONFIG)