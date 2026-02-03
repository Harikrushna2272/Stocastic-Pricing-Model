import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Stage 2: Noisy Systems (Randomness Added)")
    st.markdown("""
    **Goal:** Introduce uncertainty into the system. Real systems are rarely perfectly smooth; they have "noise".
    
    Instead of $dx/dt = v$ (constant velocity), we have:
    $$ \\frac{dx}{dt} = v + \\text{noise} $$
    
    where $\\text{noise} \\sim \\mathcal{N}(0, \\sigma^2)$ (Normal distribution).
    """)

    # Parameters
    st.sidebar.subheader("Parameters")
    v = st.sidebar.number_input("Velocity (drift)", value=1.0)
    sigma = st.sidebar.slider("Noise Level (sigma)", 0.0, 5.0, 1.0)
    n_paths = st.sidebar.slider("Number of Simulations", 1, 50, 10)
    T = 100
    
    # Simulation
    t = np.arange(T)
    
    # Deterministic Path
    x_det = v * t
    
    # Stochastic Paths
    st.subheader("Simulation Results")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot multiple noisy paths
    for i in range(n_paths):
        # Noise at each step (velocity perturbation)
        noise = np.random.normal(0, sigma, size=T)
        # Velocity at each step
        v_noisy = v + noise
        # Position is cumulative sum of velocity (integration)
        x_noisy = np.cumsum(v_noisy)
        
        ax.plot(t, x_noisy, alpha=0.4, lw=1)

    # Plot deterministic mean
    ax.plot(t, x_det, 'k--', label='Deterministic (Zero Noise)', lw=2)
    
    ax.set_title(f"Position vs Time ({n_paths} runs)")
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Position")
    ax.legend()
    ax.grid(True)
    
    st.pyplot(fig)

    st.info("Notice how the paths diverge over time. The 'cone' of uncertainty gets wider. This is the precursor to Brownian Motion.")
