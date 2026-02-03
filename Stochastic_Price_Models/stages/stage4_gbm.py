import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Stage 4: Geometric Brownian Motion (Stock Model)")
    st.markdown("""
    **Goal:** Model stock prices using Geometric Brownian Motion (GBM).
    
    This is the standard model used in the Black-Scholes option pricing formula.
    
    **Why not just Brownian Motion?**
    - Stock prices cannot be negative (Brownian motion can).
    - Returns are usually normally distributed, not prices.
    - Prices tend to grow exponentially (compound interest).
    
    **SDE (Stochastic Differential Equation):**
    $$ dS = \mu S dt + \sigma S dW $$
    
    **Solution:**
    $$ S(t) = S_0 \\cdot \\exp\\left( (\\mu - 0.5\\sigma^2)t + \sigma W(t) \\right) $$
    """)

    # Parameters
    st.sidebar.subheader("Parameters")
    S0 = st.sidebar.number_input("Initial Price (S0)", value=100.0)
    mu = st.sidebar.number_input("Drift (mu)", value=0.05, format="%.2f")
    sigma = st.sidebar.slider("Volatility (sigma)", 0.01, 1.0, 0.2)
    T = st.sidebar.number_input("Time Horizon (Years)", value=1.0)
    n_paths = st.sidebar.slider("Number of Paths", 1, 100, 50)
    
    steps = 252 # Daily steps for a year
    dt = T / steps
    t = np.linspace(0, T, int(steps) + 1)
    
    # Simulation
    # dW ~ N(0, dt)
    dW = np.sqrt(dt) * np.random.normal(0, 1, (n_paths, int(steps)))
    dW = np.hstack((np.zeros((n_paths, 1)), dW))
    W = np.cumsum(dW, axis=1)
    
    # GBM Formula
    # S(t) = S0 * exp( (mu - 0.5*sigma^2)*t + sigma*W(t) )
    # Note: t is a vector here, consistent with W columns
    t_matrix = np.tile(t, (n_paths, 1))
    
    drift_term = (mu - 0.5 * sigma**2) * t_matrix
    diffusion_term = sigma * W
    
    S = S0 * np.exp(drift_term + diffusion_term)
    
    # Plotting
    st.subheader("Stock Method Simulations (GBM)")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    for i in range(n_paths):
        ax.plot(t, S[i], alpha=0.5, lw=1)
        
    ax.set_title(f"Geometric Brownian Motion ({n_paths} paths)")
    ax.set_xlabel("Time (Years)")
    ax.set_ylabel("Price ($)")
    ax.grid(True)
    
    # Show theoretical expected value: E[S(t)] = S0 * exp(mu * t)
    expected_val = S0 * np.exp(mu * t)
    ax.plot(t, expected_val, 'k--', label='Expected Value (Drift)', lw=2)
    ax.legend()
    
    st.pyplot(fig)
    
    st.success(f"Simulated {n_paths} paths. The black dashed line shows the theoretical expected growth purely from drift.")
