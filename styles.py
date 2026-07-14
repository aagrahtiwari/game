import streamlit as st

def apply_custom_styles():
    st.markdown("""
        <style>
        div[data-testid="column"] {
            padding: 0 !important;
        }
        div[data-testid="stHorizontalBlock"] {
            gap: 0rem !important;
        }
        .stButton>button {
            width: 100%;
            aspect-ratio: 1 / 1;
            font-size: 5em;
            font-weight: bold;
            border-radius: 0px;
            transition: all 0.3s ease;
            margin: 0;
            background-color: #f0f2f6;
            color: #1f2937;
            border: 2px solid #e5e7eb;
        }
        .stButton>button:hover {
            transform: scale(1.05);
            background-color: #e5e7eb;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        }
        
        .c4-btn>button {
            height: 60px;
            border-radius: 50%;
            font-size: 2em;
            background-color: #ffffff;
            border: 4px solid #3b82f6;
        }
        
        .c4-btn-red>button {
            height: 60px;
            border-radius: 50%;
            font-size: 2em;
            background-color: #ef4444;
            border: 4px solid #b91c1c;
            color: transparent;
        }
        
        .c4-btn-yellow>button {
            height: 60px;
            border-radius: 50%;
            font-size: 2em;
            background-color: #eab308;
            border: 4px solid #a16207;
            color: transparent;
        }

        h1, h2, h3 {
            text-align: center;
            font-family: 'Inter', sans-serif;
            color: #111827;
        }
        
        .win-text {
            color: #10b981;
            font-size: 2em;
            text-align: center;
            font-weight: bold;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        </style>
    """, unsafe_allow_html=True)
