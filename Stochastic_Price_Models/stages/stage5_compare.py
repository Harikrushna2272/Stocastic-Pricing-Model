import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Stage 5: Comparison")
    st.markdown("""
    **Goal:** Compare all the models we've built side-by-side to see the evolution.
    
    | Model | Formula | Description |
    |---|---|---|
    | **Deterministic** | $x(t) = x_0 + vt$ | Predictable straight line |
    | **Noisy System** | $dx/dt = v + \\text{noise}$ | Wobbles around the line |
    | **Brownian Motion** | $dW = Z\\sqrt{dt}$ | Random walk from 0 |
    | **GBM (Stock)** | $dS = \\mu S dt + \\sigma S dW$ | Exponential random growth |
    """)

    T = 1.0
    steps = 1000
    dt = T / steps
    t = np.linspace(0, T, steps + 1)
    
    # Common Randomness
    Z = np.random.normal(0, 1, steps)
    dW = np.zeros(steps + 1)
    dW[1:] = np.sqrt(dt) * Z
    W = np.cumsum(dW)
    
    # 1. Deterministic (linear growth)
    x_det = t 
    
    # 2. Noisy (velocity + noise)
    # Using small noise for visualization
    v_noisy = 1.0 + np.random.normal(0, 5, steps) 
    x_noisy = np.cumsum(np.hstack(([0], v_noisy * dt))) # simple euler
    
    # 3. Brownian
    x_brown = W
    
    # 4. GBM
    # drift=0.5, sigma=0.5, S0=1
    mu = 0.5
    sigma = 0.5
    S0 = 1.0
    x_gbm = S0 * np.exp((mu - 0.5*sigma**2)*t + sigma*W)
    
    # Plotting
    fig, ax = plt.subplots(2, 2, figsize=(12, 10))
    
    ax[0,0].plot(t, x_det, 'b')
    ax[0,0].set_title("Deterministic Motion")
    
    ax[0,1].plot(t, x_noisy, 'g', alpha=0.7)
    ax[0,1].set_title("Noisy Velocity")
    
    ax[1,0].plot(t, x_brown, 'purple')
    ax[1,0].set_title("Brownian Motion (Random Walk)")
    
    ax[1,1].plot(t, x_gbm, 'red')
    ax[1,1].set_title("Geometric Brownian Motion (Stock)")
    
    for a in ax.flat:
        a.grid(True)
    
    st.pyplot(fig)
