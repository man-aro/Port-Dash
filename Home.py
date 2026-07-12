import streamlit as st

st.set_page_config(layout="wide")

st.markdown(
    """ 
    <div style="text-align: center; margin-bottom: 10px;">
        <h1 style="font-size: 15px; margin-bottom: 0;">ॐ</h1>
    </div>
    """, unsafe_allow_html=True
)


st.title('Portfolio Analytics Dashboard')
st.write('Author: Manish Rajkumar Arora')

# Overview
st.markdown(
    """
    Welcome to the Financial Analytics Dashboard. 
    This platform features two primary modules: **Stock Comparison**, which enables relative performance tracking for up to 3 equities over a 2 year horizon, and **Portfolio Construction and Analysis**, which supports custom asset allocation, historical backtesting, and scenario simulations for up to 20 stocks.
    Please select your preferred module from the navigation menu to begin your analysis.
    """
)

st.divider()

# Module 1
st.subheader("Stock Comparison")
st.markdown(
    "This module supports the simultaneous comparison of up to 3 stocks (daily frequency) "
    "within an analytical lookback window capped at a maximum of 2 years prior to the current date. "
    "To ensure a seamless user experience and tailored reporting, please specify your preferred "
    "visualization layout before processing your data query:"
)
st.markdown(
    """
* **Unified View (Combined):** Aggregates all tickers into a single, cohesive figure to track relative performance over time.
* **Segmented View (Individual):** Renders independent, dedicated charts for isolated analysis of each stock.
"""
)

st.divider()

# Module 2
st.subheader("Portfolio Construction and Analysis")
st.markdown(
    "This module facilitates the construction, backtesting, and simulation of custom equity "
    "portfolios containing a maximum of 20 assets, benchmarked against the S&P 500 index."
)
st.markdown(
    """
**Core Capabilities:**
* **Asset Allocation:** Support for 4 distinct optimization methodologies (*Equal Allocation*, *Maximum Sharpe Ratio*, *Minimum Variance*, and *Efficient Frontier*).
* **Historical Backtesting:** Retrospective performance and risk analysis dating back up to 2 years from the current date.
* **Scenario Analysis:** Monte Carlo simulations to model potential future outcomes under varying market conditions from the selected date.
* **Performance and Risk Analysis:** Comprehensive risk and performance metrics available across all historical, current, and simulated portfolios.
"""
)

st.error(
    """
    **Disclaimer:**
        *Optimization results are based on historical data and do not constitute a prediction or guarantee of future performance. 
        Actual portfolio returns may vary significantly from target goals outside the evaluated historical parameters.* 
        Furthermore, this version of the dashboard uses 3-month Treasury Bills as the risk-free rate, and does not support short-selling and the inclusion of transaction costs. 
        These features, along with additional choices for risk-free rate selection will be included in the next update. 
    """)


#streamlit run Home.py