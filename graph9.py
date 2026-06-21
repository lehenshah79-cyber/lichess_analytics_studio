import streamlit as st
import plotly.express as px
from config import USERNAME, ZOOM_FREE_CONFIG
from data import calculate_game_results

def render(df_raw):
    df_g9 = df_raw.copy()
    df_g9['game_result'] = calculate_game_results(df_g9, USERNAME)
    df_g9['hour'] = df_g9['game_datetime'].dt.hour
    df_g9['day_of_week'] = df_g9['game_datetime'].dt.day_name()
    
    days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    heatmap_summary = df_g9.groupby(['day_of_week', 'hour'])['game_result'].apply(lambda x: (x == 'win').sum() / len(x) * 100).reset_index()
    heatmap_summary.columns = ['Day', 'Hour', 'Win Rate (%)']
    
    pivot_df = heatmap_summary.pivot(index='Day', columns='Hour', values='Win Rate (%)').reindex(days_order).fillna(0)
    
    fig = px.imshow(pivot_df, labels=dict(x="Hour of the Day (24-Hour Format UTC)", y="Day of the Week", color="Win Rate (%)"), x=pivot_df.columns, y=pivot_df.index, color_continuous_scale='RdYlGn', title="My Best and Worst Times to Play Chess")
    fig.update_layout(dragmode=False)
    st.plotly_chart(fig, use_container_width=True, config=ZOOM_FREE_CONFIG)