import streamlit as st
import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

def run():
    st.header("Stage 6: Real Market Link")
    st.markdown("""
    **Goal:** Validate our models against reality.
    
    We will download real stock data and check if the daily returns follow a Normal Distribution, which is a key assumption of Geometric Brownian Motion.
    """)
    
    ticker = st.text_input("Enter Ticker Symbol", value="AAPL")
    
    if st.button("Analyze Real Data"):
        with st.spinner(f"Downloading data for {ticker}..."):
            try:
                data = yf.download(ticker, period="2y", interval="1d")
                if data.empty:
                    st.error("No data found.")
                    return
                
                # Calculate Daily Returns
                # R_t = (P_t - P_{t-1}) / P_{t-1}
                # Log returns are often used: r_t = ln(P_t / P_{t-1})
                data['Returns'] = data['Close'].pct_change().dropna()
                data['LogReturns'] = np.log(data['Close'] / data['Close'].shift(1)).dropna()
                
                # Plotting
                st.subheader(f"Analysis of {ticker}")
                
                fig, ax = plt.subplots(1, 2, figsize=(14, 5))
                
                # Price History
                ax[0].plot(data['Close'])
                ax[0].set_title(f"{ticker} Price History")
                ax[0].set_xlabel("Date")
                ax[0].set_ylabel("Price")
                ax[0].grid(True)
                
                # Histogram of Returns
                returns = data['LogReturns'].dropna()
                mu_real = returns.mean()
                sigma_real = returns.std()
                
                ax[1].hist(returns, bins=50, density=True, alpha=0.6, color='b', label='Real Returns')
                
                # Overlay Normal Distribution
                xmin, xmax = ax[1].get_xlim()
                x = np.linspace(xmin, xmax, 100)
                p = (1 / (sigma_real * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu_real) / sigma_real)**2)
                ax[1].plot(x, p, 'k', linewidth=2, label='Normal Dist Fit')
                ax[1].set_title("Distribution of Daily Returns")
                ax[1].legend()
                ax[1].grid(True)
                
                st.pyplot(fig)
                
                col1, col2 = st.columns(2)
                col1.metric("Daily Drift (Mean Return)", f"{mu_real:.5f}")
                col2.metric("Daily Volatility (Std Dev)", f"{sigma_real:.5f}")
                
            except Exception as e:
                st.error(f"Error: {e}")
