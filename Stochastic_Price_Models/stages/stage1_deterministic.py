import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.header("Stage 1: Deterministic Motion (Pure Calculus)")
    st.markdown("""
    **Goal:** Understanding deterministic systems where the future is fully predictable given initial conditions.
    
    In a deterministic world (classical physics), if we know the starting position, velocity, and acceleration, we know exactly where the object will be at any future time $t$.
    
    **Equations of Motion:**
    $$ \\frac{dx}{dt} = v $$
    $$ \\frac{dv}{dt} = a $$
    
    Analytical solution for constant acceleration:
    $$ v(t) = v_0 + a \\cdot t $$
    $$ x(t) = x_0 + v_0 \\cdot t + \\frac{1}{2} a \\cdot t^2 $$
    """)

    # Sidebar parameters
    st.sidebar.subheader("Parameters")
    x0 = st.sidebar.number_input("Initial Position (x0)", value=0.0)
    v0 = st.sidebar.number_input("Initial Velocity (v0)", value=10.0)
    a = st.sidebar.slider("Acceleration (a)", min_value=-10.0, max_value=10.0, value=-9.8)
    T = st.sidebar.slider("Time Horizon (T)", min_value=1.0, max_value=20.0, value=10.0)
    dt = 0.01

    # Simulation
    t = np.arange(0, T, dt)
    
    # Deterministic equations
    v = v0 + a * t
    x = x0 + v0 * t + 0.5 * a * t**2

    # Plotting
    st.subheader("Simulation Results")
    
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    
    # Position Plot
    ax[0].plot(t, x, label='Position x(t)', color='blue')
    ax[0].set_title("Position vs Time")
    ax[0].set_xlabel("Time (s)")
    ax[0].set_ylabel("Position (m)")
    ax[0].grid(True)
    ax[0].legend()
    
    # Velocity Plot
    ax[1].plot(t, v, label='Velocity v(t)', color='red')
    ax[1].set_title("Velocity vs Time")
    ax[1].set_xlabel("Time (s)")
    ax[1].set_ylabel("Velocity (m/s)")
    ax[1].grid(True)
    ax[1].legend()

    st.pyplot(fig)

    st.info("Notice: No matter how many times you run this (refresh), the lines are identical. This is *Deterministic*.")
