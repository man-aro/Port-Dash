import streamlit as st
import PortDash
import datetime 
from datetime import date, datetime
from dateutil.relativedelta import relativedelta
import pandas as pd

st.set_page_config(layout="wide")

st.markdown(
    """ 
    <div style="text-align: center; margin-bottom: 10px;">
        <h1 style="font-size: 15px; margin-bottom: 0;">ॐ</h1>
    </div>
    """, unsafe_allow_html=True
)


st.title('Stock Comparison')
st.write('Author: Manish Rajkumar Arora')

with st.expander("View Guidelines", expanded=True):
    st.markdown("""
                This dashboard **supports the simultaneous comparison of up to 3 stocks (frequency: daily) within an analytical lookback window capped at a maximum of 2 years prior to the current date**. 
                To ensure a seamless user experience and tailored reporting, please specify your preferred visualization layout before processing your data query. 
                You can select either a **Unified (Combined) View**, or a **Segmented (Individual) View**. 
                *  Unified View (Combined): Aggregates all tickers into a single, cohesive figure to track relative performance over time.
                *  Segmented View (Individual): Renders independent, dedicated charts for isolated analysis of each stock.
        """
    )

st.subheader("Select a maximum of 3 stocks to compare.")


def reset_widgets():
    for i in range(3 + 1):
        st.session_state[f"Stock {i}"] = ' '


left, mid, right = st.columns([6,2,2])

with left:
    Date_range = st.date_input("Select Date Range", value=[date.today() - relativedelta(years=2) - relativedelta(days=1), date.today()- relativedelta(days=1)], 
                                                           max_value = (date.today() - relativedelta(days=1)))
    
with mid: 
    Vis_Lay = st.radio("Visualisation Layout", options = ['Unified (Combined)', 'Segmented (Individual)'], horizontal = True)

with right: 
    _, btn_center = st.columns(2)
    with btn_center:
        st.button("Reset", on_click = reset_widgets)

if len(Date_range) == 2:
    start_date, end_date = Date_range
    
else:
    st.info("Please select a Date Range.")


col1, col2, col3 = st.columns(3)

with col1:
    select_stock_1 = st.selectbox("Select Stock 1", PortDash.Stock_Tickers(), key = 'Stock 1')
    if select_stock_1 == ' ':
        st.write(' ')
        stock_1_ticker = ' '
    else:
        stock_1_name = select_stock_1.split(("("))[0]
        stock_1_ticker = select_stock_1.split(("("))[-1].strip(")")
        st.write("Stock Name: " + stock_1_name + ", Ticker: " + stock_1_ticker)
        
with col2:
    select_stock_2 = st.selectbox("Select Stock 2", PortDash.Stock_Tickers(), key = 'Stock 2')
    if select_stock_2 == ' ':
        st.write(' ')
        stock_2_ticker = ' '
    else:
       stock_2_name = select_stock_2.split(("("))[0]
       stock_2_ticker = select_stock_2.split(("("))[-1].strip(")")
       st.write("Stock Name: " + stock_2_name + ", Ticker: " + stock_2_ticker) 
       
with col3:
    select_stock_3 = st.selectbox("Select Stock 3", PortDash.Stock_Tickers(), key = 'Stock 3')
    if select_stock_3 == ' ':
        st.write(' ')
        stock_3_ticker = ' '
    else:
       stock_3_name = select_stock_3.split(("("))[0]
       stock_3_ticker = select_stock_3.split(("("))[-1].strip(")")
       st.write("Stock Name: " + stock_3_name + ", Ticker: " + stock_3_ticker) 



if select_stock_1 is not ' ' or select_stock_2 is not ' ' or select_stock_3 is not ' ':
    
    st.subheader("Price, Dividends, Returns & Volume Insights.")

    C_1, C_2, C_3 = st.columns([1, 1, 1])

    with C_1:
        Metric = st.selectbox("Select Metric", [' ', 'Adj Close', 'Dividends', 'Returns', 'Volume'])
    with C_2: 
        Type = st.selectbox("Select Plot", [' ', 'Line', 'Bar', 'Candle Stick'])
    with C_3: 
        Des_Stats = st.radio("Display Descriptive Statistics", options = ['Yes', 'No'], horizontal= True)


    
    if Vis_Lay == 'Unified (Combined)':

        ticker = [stock_1_ticker, stock_2_ticker, stock_3_ticker]
        ticker = [t for t in ticker if t != ' ']

        if Type == 'Candle Stick':
            st.info("Metric Selection is restricted to 'Adj Close', as 'Open', 'High' and 'Low' prices are included by default. Furthermore, descriptive statistics are not available for candlestick charts because these charts rely on visual shapes and patterns rather than simple averages.")
            if Metric == 'Adj Close':
                PortDash.Unified_Plots(ticker, start_date, end_date, Metric, Type)
            else: 
                st.info("Please select 'Adj Close' as a Metric.")
        else:
            if Metric == ' ':
                st.info("Please Select a Metric.")
            else:
                PortDash.Unified_Plots(ticker, start_date, end_date, Metric, Type)
                if Des_Stats == 'Yes':
                    PortDash.Unified_Descriptive_Stat(ticker, Metric, start_date, end_date)
                else:
                    st.info("Select 'Yes' to display descriptive statitics of plotted Metric. ")
        

    else: 
        
        ticker = [stock_1_ticker, stock_2_ticker, stock_3_ticker]
        ticker = [t for t in ticker if t != ' ']
        
        if Type == 'Candle Stick':
            
            st.info("Metric Selection is restricted to 'Adj Close', as 'Open', 'High' and 'Low' prices are included by default. Furthermore, descriptive statistics are not available for candlestick charts because these charts rely on visual shapes and patterns rather than simple averages.")
            if Metric == 'Adj Close':
                if len(ticker) == 1:
                    PortDash.Segmented_Plots(ticker[0], start_date, end_date, Metric, Type, 1)
                elif len(ticker) == 2:
                    c_2_1, c_2_2 = st.columns(2)
                    with c_2_1:
                        PortDash.Segmented_Plots(ticker[0], start_date, end_date, Metric, Type, 1)
                    with c_2_2:
                        PortDash.Segmented_Plots(ticker[1], start_date, end_date, Metric, Type, 2)
                else:
                    c_3_1, c_3_2, c_3_3 = st.columns(3)
                    with c_3_1: 
                        PortDash.Segmented_Plots(ticker[0], start_date, end_date, Metric, Type, 1)
                    with c_3_2:
                        PortDash.Segmented_Plots(ticker[1], start_date, end_date, Metric, Type, 2)
                    with c_3_3:
                        PortDash.Segmented_Plots(ticker[2], start_date, end_date, Metric, Type, 3)
            else:
                st.info("Please select either 'Adj Close' as a Metric.")
        
        else:
            if Metric == ' ':
                st.info("Please Select a Metric.")
            else:
                if len(ticker) == 1:
                    PortDash.Segmented_Plots(ticker[0], start_date, end_date, Metric, Type, 1)

                    if Des_Stats == 'Yes':
                        PortDash.Segmented_Descriptive_Stat(ticker[0], Metric, start_date, end_date)
                    else:
                        st.info("Select 'Yes' to display descriptive statitics of plotted Metric.")

                elif len(ticker) == 2: 
                    c_2_1, c_2_2 = st.columns(2)
                    with c_2_1:
                        PortDash.Segmented_Plots(ticker[0], start_date, end_date, Metric, Type, 1)
                    with c_2_2:
                        PortDash.Segmented_Plots(ticker[1], start_date, end_date, Metric, Type, 2)
                    
                    if Des_Stats == 'Yes':
                        with c_2_1:
                            PortDash.Segmented_Descriptive_Stat(ticker[0], Metric, start_date, end_date)
                        with c_2_2:
                            PortDash.Segmented_Descriptive_Stat(ticker[1], Metric, start_date, end_date)
                    else:
                        st.info("Select 'Yes' to display descriptive statitics of plotted Metric. ")

                else:
                    c_3_1, c_3_2, c_3_3 = st.columns(3)
                    with c_3_1: 
                        PortDash.Segmented_Plots(ticker[0], start_date, end_date, Metric, Type, 1)
                    with c_3_2:
                        PortDash.Segmented_Plots(ticker[1], start_date, end_date, Metric, Type, 2)
                    with c_3_3:
                        PortDash.Segmented_Plots(ticker[2], start_date, end_date, Metric, Type, 3)

                    if Des_Stats == 'Yes':
                        with c_3_1:
                            PortDash.Segmented_Descriptive_Stat(ticker[0], Metric, start_date, end_date)
                        with c_3_2:
                            PortDash.Segmented_Descriptive_Stat(ticker[1], Metric, start_date, end_date)
                        with c_3_3:
                            PortDash.Segmented_Descriptive_Stat(ticker[2], Metric, start_date, end_date)
                    else:
                        st.info("Select 'Yes' to display descriptive statitics of plotted Metric. ")    

    st.subheader("Segmented Technical Analysis.")
    
    if Vis_Lay == 'Unified (Combined)':
        st.info("Technical Analysis is only valid for the Segmented (Individual) Visualisation Layout.")
    else: 
        st.write("For all technical analysis conducted, 'Adj Close' prices are considered.")
        tc_1, tc_2= st.columns(2)
    
        with tc_1:
            Tech_Metric = st.selectbox("Select Metric", [' ', 'Adj Close'])
            
        with tc_2: 
            Chart = st.selectbox("Select Chart", [' ', 'Line',  'Candle Stick (OHLC)'])

        if Tech_Metric == ' ':
            st.info("Please Select a Metric for Technical Analysis.")
        else: 
            tc_1_1, tc_1_2 = st.columns([2,1])
            with tc_1_1:
                indicator = st.selectbox("Select Indicator", [' ', 'Simple Moving Average (SMA)', 'Exponential Moving Average (EMA)', 
                                                                    'Bollinger Bands (SMA)'])

            with tc_1_2:
                window_size = st.selectbox("Window Size", [' ', '5', '10', '20', '30', '60', '90', '180', '365'])
                        
            if indicator is ' ' or window_size is ' ':
                st.info("Please select an Indicator AND Window Size for Technical Analysis.")
            else:
                if len(ticker) == 1:
                    PortDash.Tech_Segmented_Plots(ticker[0], start_date, end_date, indicator, window_size,  Chart, 1)
                elif len(ticker) == 2:
                    tcp_1, tcp_2 = st.columns(2)
                    with tcp_1:
                        PortDash.Tech_Segmented_Plots(ticker[0], start_date, end_date, indicator, window_size,  Chart, 1)
                    with tcp_2:
                        PortDash.Tech_Segmented_Plots(ticker[1], start_date, end_date, indicator, window_size,  Chart, 2)            
                else:
                    tcp_1_1, tcp_2_2, tcp_3_3 = st.columns(3)
                    with tcp_1_1: 
                        PortDash.Tech_Segmented_Plots(ticker[0], start_date, end_date, indicator, window_size,  Chart, 1)
                    with tcp_2_2:
                        PortDash.Tech_Segmented_Plots(ticker[1], start_date, end_date, indicator, window_size,  Chart, 2)
                    with tcp_3_3:
                        PortDash.Tech_Segmented_Plots(ticker[2], start_date, end_date, indicator, window_size,  Chart, 3)     
else: 
    st.info("Please select up to a maximum of 3 stocks.")