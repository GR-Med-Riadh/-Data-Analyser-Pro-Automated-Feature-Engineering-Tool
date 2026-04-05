import streamlit as st
import pandas as pd
import numpy as np

# --- CONFIGURATION ET FONCTIONS ---
st.set_page_config(page_title="Data Analyser Pro", layout="wide")

def clean_nans_streamlit(df):
    st.subheader("🧹 1. Data Cleaning (NaN Management)")
    missing_data = df.isna().sum()
    total_missing = missing_data.sum()
    
    if total_missing == 0:
        st.success("🎉 No missing values found!")
        return df
    
    col1, col2 = st.columns(2)
    with col1:
        strategy = st.selectbox("Select cleaning strategy", ["drop", "mean", "median", "ffill"])
    
    if st.button("Apply Cleaning"):
        if strategy == "drop": df_cleaned = df.dropna()
        elif strategy == "mean": df_cleaned = df.fillna(df.mean(numeric_only=True))
        elif strategy == "median": df_cleaned = df.fillna(df.median(numeric_only=True))
        elif strategy == "ffill": df_cleaned = df.fillna(method='ffill')
        
        st.session_state.df_clean = df_cleaned # On stocke le résultat propre
        st.success(f"✅ Cleaned! {df.shape[0] - df_cleaned.shape[0]} rows removed.")
        return df_cleaned
    return df

def extract_custom_features(df, target, lags, window, mean, min_val, max_val, std):
    df_feat = df.copy()
    
    # --- LA CORRECTION EST ICI ---
    # errors='coerce' transformera tout ce qui n'est pas un chiffre en NaN.
    df_feat[target] = pd.to_numeric(df_feat[target], errors='coerce')
    
    # On gère les dates si elles existent
    date_col = next((c for c in df_feat.columns if 'date' in c.lower() or 'time' in c.lower()), None)
    if date_col:
        df_feat[date_col] = pd.to_datetime(df_feat[date_col], errors='coerce')
    
    # --- CALCULS ---
    for l in lags:
        df_feat[f'lag_{l}'] = df_feat[target].shift(l)
        
    rolling = df_feat[target].rolling(window=window)
    
    # On ajoute numeric_only=True par sécurité pour les calculs rolling
    if mean: df_feat[f'rolling_mean_{window}'] = rolling.mean()
    if min_val: df_feat[f'rolling_min_{window}'] = rolling.min()
    if max_val: df_feat[f'rolling_max_{window}'] = rolling.max()
    if std: df_feat[f'rolling_std_{window}'] = rolling.std()
    
    # On supprime les NaN créés par la conversion ou le rolling
    return df_feat.dropna().reset_index(drop=True)

# --- APP MAIN ---
st.title("📊 Universal Data Analysis & Processing")

# UN SEUL UPLOADER POUR TOUT LE SCRIPT
uploaded_file = st.file_uploader("Choose a file (CSV or TXT)", type=["csv", "txt"])

if uploaded_file is not None:
    # On charge le fichier une seule fois dans la session
    if 'raw_df' not in st.session_state:
        st.session_state.raw_df = pd.read_csv(uploaded_file, sep=None, engine='python')

    df = st.session_state.raw_df

    # --- PARTIE 1 : SUMMARY (Ton premier bloc) ---
    st.header("📌 General Overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", f"{df.shape[0]:,}")
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing Data", f"{(df.isnull().sum().sum() / df.size) * 100:.2f}%")
    
    with st.expander("👀 See Data Preview"):
        st.write(df.head(10))

    st.divider()

    # --- PARTIE 2 : CLEANING ---
    # On travaille sur le DF propre s'il existe, sinon sur le raw
    current_df = st.session_state.get('df_clean', df)
    df_after_clean = clean_nans_streamlit(current_df)

    st.divider()

    # --- PARTIE 3 : FEATURE ENGINEERING (Sidebar) ---
    st.sidebar.header("⚙️ Feature Engineering")
    target_col = st.sidebar.selectbox("Target Column", df_after_clean.columns)
    lags_to_add = st.sidebar.multiselect("Select Lags", [1, 3, 6, 12, 24, 144], default=[1])
    
    st.sidebar.subheader("Rolling Statistics")
    window_size = st.sidebar.number_input("Window Size", 2, 500, 6)
    s_mean = st.sidebar.checkbox("Mean", True)
    s_min = st.sidebar.checkbox("Min", True)
    s_max = st.sidebar.checkbox("Max", True)
    s_std = st.sidebar.checkbox("Std", False)

    if st.sidebar.button("Generate Features"):
        final_df = extract_custom_features(df_after_clean, target_col, lags_to_add, 
                                          window_size, s_mean, s_min, s_max, s_std)
        st.session_state.df_final = final_df
        st.sidebar.success("✅ Features generated!")

    if 'df_final' in st.session_state:
        st.subheader("🚀 Final Processed Dataset")
        st.dataframe(st.session_state.df_final.head(20))
        st.download_button("Download Processed Data", st.session_state.df_final.to_csv(index=False), "processed_data.csv")