import streamlit as st

def render(df_raw):
    df_g10 = df_raw.copy()
    df_g10["year"] = df_g10["game_datetime"].dt.year
    df_g10["month"] = df_g10["game_datetime"].dt.strftime("%B")
    
    available_years = sorted(df_g10["year"].dropna().unique().astype(int), reverse=True)
    target_year = st.selectbox("Select Timeline Tracking Year:", options=available_years)
    
    year_df = df_g10[df_g10["year"] == target_year].copy()
    if not year_df.empty:
        months_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
        month_counts = year_df["month"].value_counts().reindex(months_order).fillna(0)
        st.bar_chart(month_counts)