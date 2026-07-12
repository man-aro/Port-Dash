import streamlit as st
import PortDash
import datetime 
from datetime import date, datetime
from dateutil.relativedelta import relativedelta
import pandas as pd
import numpy as np


st.set_page_config(layout="wide")

st.markdown(
    """ 
    <div style="text-align: center; margin-bottom: 10px;">
        <h1 style="font-size: 15px; margin-bottom: 0;">ॐ</h1>
    </div>
    """, unsafe_allow_html=True
)

st.title('Portfolio Construction and Analytics.')
st.write('Author: Manish Rajkumar Arora')

with st.expander("View Guidelines", expanded=True):
    st.markdown("""
                This dashboard facilitates the construction, backtesting, and simulation of custom equity portfolios containing a maximum of 20 assets, with the S&P 500 index considered as a market benchmark.

                #### Core Capabilities
                * **Asset Allocation:** Support for **4 distinct optimization methodologies**: *Equal Allocation*, *Mean-Variance (Maximum Sharpe Ratio)*, *Mean-Variance (Minimum Variance)*, and *Efficient Frontier (Risk Preference)*.
                * **Historical Backtesting:** Retrospective performance and risk analysis dating back **up to 2 years** from the current date.
                * **Scenario Analysis:** Integration of Monte Carlo simulations to model **potential** future outcomes under varying market conditions, from the selected date.
                * **Performance and Risk Analysis:** Comprehensive risk and performance metrics available across all historical, current, and simulated portfolios.
                """
    )

    st.error("""
        **Disclaimer:** *Optimization results are based on historical data and do not constitute a prediction or guarantee of future performance. 
        Actual portfolio returns may vary significantly from target goals outside the evaluated historical parameters.* Furthermore, this version of the dashboard uses 3-month Treasury Bills as the risk-free rate, and does not support short-selling and the inclusion of transaction costs. 
        These features, along with additional choices for risk-free rate selection will be included in the next update. 
        """)

st.header("Portfolio Construction")

def reset_widgets():
    st.session_state["date_input"] = None
    st.session_state["stock_slider"] = 2
    for i in range(Stock_Num + 1):
        st.session_state[f"stock_widget_{i}"] = ' '
    st.session_state["Asset Allocation"] = ' '
    st.session_state["Period"] = ' '


col1, col2,col3, col4, col5 = st.columns([1, 2, 2, 1, 1])
with col1:
    Date = st.date_input("Select a Date.", value= None, min_value =  date.today() - relativedelta(years=2),  
                         max_value=date.today()- relativedelta(days=1), key = "date_input") 
with col2: 
    Stock_Num = st.slider('Select a minimum of 2 stocks and a maximum of 20 stocks.',
                           min_value=2, max_value=20, key = "stock_slider")
with col3: 
    Asset_Allocation = st.selectbox("Asset Allocation Method", options = [' ', 'Equal Allocation', 'Mean Variance (Max. Sharpe Ratio)', 
                                                                          'Mean Variance (Min. Variance)', 
                                                                          'Efficient Frontier (Risk Preference)'], 
                                                                          key = 'Asset Allocation')
with col4: 
    Period = st.selectbox("Period", options = [' ', '6 months', '1 year', '2 years'], key = 'Period')

with col5:
    _, btn_center = st.columns(2)
    with btn_center:
        st.button("Reset", on_click = reset_widgets)


if Date == None: 
    st.info("Select a date within the maximum 2 year lookback period.")
else: 
    stock_columns_1 = st.columns(4)
    selected_stocks = {}
    ticker = {}
    
    PortDash.Stock_Columns(1, Stock_Num, stock_columns_1, selected_stocks, ticker)
    if Stock_Num > 4:
        PortDash.Stock_Columns(5, Stock_Num, stock_columns_1, selected_stocks, ticker)
        if Stock_Num > 8: 
            PortDash.Stock_Columns(9, Stock_Num, stock_columns_1, selected_stocks, ticker)
            if Stock_Num > 12:
                PortDash.Stock_Columns(13, Stock_Num, stock_columns_1, selected_stocks, ticker)
                if Stock_Num > 16:
                    PortDash.Stock_Columns(17, Stock_Num, stock_columns_1, selected_stocks, ticker)
        
    
    all_values = list(selected_stocks.values())
    duplicates = len(all_values) - len(set(all_values))
    if ' ' in all_values:
        st.info("Select the desired number of unique stocks. ")
    else:
        if duplicates > 0:
            st.info("Avoid duplicate selection of stocks.")

        if Asset_Allocation == ' ':
            st.info("Select an approach for Allocating Assets.")
        
        if Asset_Allocation ==  'Efficient Frontier (Risk Preference)':
            Risk_range = np.array(PortDash.Weights(Date, Stock_Num, ticker, Period)[4][2])
            prefered_risk = st.select_slider('Select a Preferred Level of Risk (%)', options = Risk_range)
        else:
            prefered_risk = None
        
        if Period == ' ':
            st.info("Select an appropriate period for computing Portfolio Variance.")
        else: 
            st.subheader('Efficient Frontier')
            weights = PortDash.Weights(Date, Stock_Num, ticker, Period)
            st.plotly_chart(PortDash.Efficient_Frontier_Plot(Asset_Allocation, weights, preferred_risk = prefered_risk))
            
            st.subheader('Portfolio Analytics')
<<<<<<< HEAD:pages/2 Portfolio Construction and Analysis.py
            
=======
            Port_Radio = st.radio(' ', options = ['Portfolio Breakdown', 'Correlation Matrix', 'Historical Performance', 
                                                  'Performance & Risk Metrics', ], horizontal= True)
            

>>>>>>> 71fd399 (Auto-sync: file changes):pages/Portfolio Construction and Analysis.py
            st.badge('**Portfolio Breakdown**')
            PB_1, PB_2 = st.columns(2)
            PC = PortDash.PortFolio_Construction(Asset_Allocation, Date, ticker, Period, weights, prefered_risk)
            
            with PB_1:
                st.dataframe(PC[0], hide_index = True)
            with PB_2:
<<<<<<< HEAD:pages/2 Portfolio Construction and Analysis.py
                CB_1, CB_2 = st.columns([1,3])
                with CB_2:
                    st.dataframe(PC[1], hide_index = True, use_container_width = True)
                    st.plotly_chart(PC[2], use_container_width = True)
=======
                CB_1, CB_2,CB_3 = st.columns([1,2,1])
                with CB_2:
                    st.plotly_chart(PC[2], use_container_width = True)
                    st.dataframe(PC[1], hide_index =True)
            
            st.plotly_chart(PC[3], use_container_width = True)


            if Port_Radio == 'Portfolio Breakdown':
                PB_1, PB_2 = st.columns(2)
                PC = PortDash.PortFolio_Construction(Asset_Allocation, Date, ticker, Period, weights, prefered_risk)
                
                with PB_1:
                    st.dataframe(PC[0], hide_index = True)
                with PB_2:
                    CB_1, CB_2,CB_3 = st.columns([1,2,1])
                    with CB_2:
                        st.plotly_chart(PC[2], use_container_width = True)
                        st.dataframe(PC[1], hide_index =True)
>>>>>>> 71fd399 (Auto-sync: file changes):pages/Portfolio Construction and Analysis.py
                
            Ch_1, Ch_2 = st.columns(2)
            with Ch_1:
                st.plotly_chart(PC[3], use_container_width = True)
            with Ch_2:
                st.plotly_chart(PortDash.Corr_Matrix(weights))  

            st.badge('**Historical Performance**')
            Hist_Port_Perform = PortDash.hist_port_perform(Asset_Allocation, weights, Date, Stock_Num, ticker,  prefered_risk)
            c1, c2 = st.columns([4, 3])
            with c1:
                Metric_HP = st.selectbox("Select Metric", 
                                         [' ', 'Portfolio Daily Returns (%)', 'Portfolio 1 Year Rolling Volatility (%)',
                                          'Portfolio 1 Year Rolling Beta',  'Portfolio Daily Sharpe Ratio', 
                                          'Portfolio Daily Treynor Ratio'])
                
            with c2:
                Plot_Type = st.selectbox("Select Plot", [' ', 'Line', 'Bar'])
            
            if Metric_HP == ' ' or Plot_Type == ' ':
                st.info('Select Metric and Plot for examining Historical Performance of the Portfolio.')
            else:
                l1, l2 = st.columns([7 , 3], vertical_alignment="center")
                with l1:
                    st.plotly_chart(PortDash.Plots(Asset_Allocation, Hist_Port_Perform[0], Date, Period, Plot_Type, Metric_HP, prefered_risk))
                with l2:
                    st.dataframe(PortDash.Performance_Stats(Hist_Port_Perform))
            
            st.badge("**Risk Analysis**")

            r1, r2 = st.columns([4, 8])
            with r1:
                days = st.selectbox("Days", [' ', '5', '10', '15', '20']) 
            if days == ' ':
                with r1:    
                    st.info("Select Number of Days for Risk Analysis.")
            else:
                t1, t2 = st.columns([7, 3], vertical_alignment = "center")    
                with t1:
                    st.plotly_chart(PortDash.MonteCarlo_VaR(int(days), weights, Asset_Allocation, Date, Period, prefered_risk)[1])
                with t2:
                    st.dataframe(PortDash.MonteCarlo_VaR(int(days), weights, Asset_Allocation, Date, Period, prefered_risk)[0])
  
                
            
                    
            
           

            




