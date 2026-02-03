import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Stage 3: Brownian Motion")
    st.markdown("""
    **Goal:** Simulate Brownian Motion, the mathematical foundation of stochastic calculus.
    
    Brownian motion $W(t)$ (also called the Wiener process) is constructed by summing up many small, independent random shocks.
    
    **Discrete construction:**
    $$ W(t + dt) = W(t) + \sqrt{dt} \cdot Z $$
    where $Z \sim \mathcal{N}(0, 1)$.
    
    **Properties:**
    1. $W(0) = 0$
    2. Independent increments.
    3. Gaussian increments: $W(t) - W(s) \sim \mathcal{N}(0, t-s)$
    4. Variance grows linearly with time: $\\text{Var}(W(t)) = t$.
    """)

    # Parameters
    st.sidebar.subheader("Parameters")
    T = st.sidebar.number_input("Time Horizon (T)", value=1.0)
    N = st.sidebar.number_input("Time Steps (N)", value=1000)
    n_paths = st.sidebar.slider("Number of Paths", 1, 100, 50)
    
    dt = T / N
    t = np.linspace(0, T, int(N) + 1)
    
    # Simulation
    # Generate random increments: dW ~ N(0, dt) = sqrt(dt) * Z
    # Shape: (n_paths, N)
    dW = np.sqrt(dt) * np.random.normal(0, 1, (n_paths, int(N)))
    
    # Insert 0 at the beginning for W(0)=0
    dW = np.hstack((np.zeros((n_paths, 1)), dW))
    
    # Cumulative sum to get W(t)
    W = np.cumsum(dW, axis=1)
    
    # Plotting
    st.subheader("Brownian Paths")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    for i in range(n_paths):
        ax.plot(t, W[i], alpha=0.6, lw=1)
        
    ax.set_title(f"Standard Brownian Motion ({n_paths} paths)")
    ax.set_xlabel("Time (t)")
    ax.set_ylabel("W(t)")
    ax.grid(True)
    st.pyplot(fig)
    
    # Analysis
    st.subheader("Statistical Properties")
    
    # Final values distribution
    W_T = W[:, -1]
    mean_W_T = np.mean(W_T)
    var_W_T = np.var(W_T)
    
    col1, col2 = st.columns(2)
    col1.metric("Mean of W(T) (Target ~ 0)", f"{mean_W_T:.4f}")
    col2.metric(f"Variance of W(T) (Target ~ {T})", f"{var_W_T:.4f}")
    
    st.markdown("""
    > **Observation:** notice that while the mean stays near 0, the *spread* (variance) increases with time. 
    > The theoretical variance at time $T$ is exactly $T$. 
    """)
