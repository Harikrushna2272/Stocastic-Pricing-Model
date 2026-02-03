import streamlit as st
import importlib

# Page config
st.set_page_config(page_title="Stochastic Price Models", page_icon="📈", layout="wide")

st.title("From Deterministic Motion to Stochastic Price Models 📈")
st.markdown("""
This interactive project guides you through the evolution of mathematical modeling:
1.  **Deterministic Motion**: Classical calculus (Newtonian physics).
2.  **Noisy Systems**: Adding randomness to strict laws.
3.  **Brownian Motion**: The limit of random walks (Core of Stochastic Calculus).
4.  **Geometric Brownian Motion**: The standard model for stock prices (Black-Scholes).
""")

# Sidebar Navigation
stage = st.sidebar.radio("Select Stage", [
    "1. Deterministic Motion", 
    "2. Noisy Systems", 
    "3. Brownian Motion", 
    "4. Geometric Brownian Motion",
    "5. Comparison",
    "6. Real Market Link"
])

# Routing
if stage == "1. Deterministic Motion":
    module = importlib.import_module("stages.stage1_deterministic")
    module.run()
elif stage == "2. Noisy Systems":
    module = importlib.import_module("stages.stage2_noisy")
    module.run()
elif stage == "3. Brownian Motion":
    module = importlib.import_module("stages.stage3_brownian")
    module.run()
elif stage == "4. Geometric Brownian Motion":
    module = importlib.import_module("stages.stage4_gbm")
    module.run()
elif stage == "5. Comparison":
    module = importlib.import_module("stages.stage5_compare")
    module.run()
elif stage == "6. Real Market Link":
    module = importlib.import_module("stages.stage6_real_market")
    module.run()
