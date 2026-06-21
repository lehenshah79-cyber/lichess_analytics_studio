import pandas as pd
import streamlit as st

@st.cache_data
def load_and_preprocess_base_data(file_path):
    """
    Ingests and reads the raw line-delimited JSON data file, parsing
    the Lichess ms epoch timestamps into standardized datetime objects.
    """
    df = pd.read_json(file_path, lines=True)
    if 'createdAt' in df.columns:
        df['game_datetime'] = pd.to_datetime(df['createdAt'], unit='ms')
    else:
        df['game_datetime'] = pd.NaT
    return df

def calculate_game_results(df, user):
    """
    Evaluates each row to determine if the logged user won, lost, or drew.
    Returns a pandas Series mapping outcomes cleanly.
    """
    def get_result(row):
        players = row.get('players', {})
        white_user = players.get('white', {}).get('user', {}).get('id')
        black_user = players.get('black', {}).get('user', {}).get('id')
        winner = row.get('winner')
        
        if winner == 'white':
            return 'win' if white_user == user else 'loss'
        elif winner == 'black':
            return 'win' if black_user == user else 'loss'
        return 'draw'
        
    return df.apply(get_result, axis=1)