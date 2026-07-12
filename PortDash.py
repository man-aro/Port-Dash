def Stock_Tickers ():
    
    import pandas as pd
    from pytickersymbols import PyTickerSymbols

    SP500_Stocks = list(PyTickerSymbols().get_stocks_by_index('S&P 500'))
    NDQ_Stocks = list(PyTickerSymbols().get_stocks_by_index('NASDAQ 100'))
    Total_Stocks = pd.DataFrame(SP500_Stocks + NDQ_Stocks)[['name', 'symbol', 'symbols']]

    Total_Stocks['Yahoo Ticker'] = Total_Stocks['symbols'].apply(
        lambda x: next((d['yahoo'] for d in x if d.get('currency') == 'USD'), None)
        )
    Total_Stocks.drop_duplicates(subset = 'Yahoo Ticker', inplace = True)
    Total_Stocks.drop([ 'symbol', 'symbols'], axis = 1, inplace = True)
    Total_Stocks.dropna(inplace = True)

    Total_Stocks['Search'] = Total_Stocks['name'] + str(' (') + Total_Stocks['Yahoo Ticker'] + str(')')

    return [" "] + Total_Stocks['Search'].to_list()


def Stock_Data(Ticker, Sdate, Edate):

    import yfinance as yf
    import pandas as pd
    import datetime 
    from datetime import date, datetime
    from dateutil.relativedelta import relativedelta
    
    eDate = Edate + relativedelta(days=1)

    tick = yf.Ticker(Ticker)
    hist_data =  tick.history(start = Sdate, end = eDate, auto_adjust = False)
    hist_data['Returns'] = hist_data['Adj Close'].pct_change() * 100
    hist_data['Volume'] = hist_data['Volume']/1e5
    hist_data.reset_index(inplace = True)
    return hist_data


def Unified_Plots(ticker, SDate, EDate, Metric, Type):
    import plotly.express as px
    import plotly.graph_objects as go  
    import PortDash
    import streamlit as st
    import pandas as pd


    fig = go.Figure()

    if Metric == 'Returns':
        title = 'Daily ' + Metric + ' (%)'
    elif Metric == 'Dividends':
        title = 'Dividends ($)'
    elif Metric == 'Volume':
        title = 'Daily ' + Metric + " (00000's)"
    else: 
        title = 'Daily ' + Metric + ' Price ($)'
    
    color = ['#6A097D', '#118A7E', '#FFB703']


    if Type == 'Line':
    
        for tick in range(len(ticker)):
            Stock = PortDash.Stock_Data(ticker[tick], SDate, EDate)
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Metric].round(2), mode = 'lines', name = ticker[tick], 
                                     line=dict(color=color[tick])))

        fig.update_layout(title=dict(text=title), showlegend=True, 
                    legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                    margin=dict(t=100))   
        st.plotly_chart(fig, use_container_width=True)

    elif Type == 'Bar':

        for tick in range(len(ticker)):
            Stock = PortDash.Stock_Data(ticker[tick], SDate, EDate)
            fig.add_trace(go.Bar(x = Stock["Date"], y = Stock[Metric].round(2), name = ticker[tick], 
                                 marker=dict(color=color[tick])))

        fig.update_layout(title=dict(text=title), showlegend=True, 
                          legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                          margin=dict(t=100))
        st.plotly_chart(fig, use_container_width=True)

    elif Type == 'Candle Stick':

        increase_colour = ["#23c22e", "#ba9a0d", "#45b8de"]
        decrease_colour = ["#f63b6a", '#9333ea', "#e90f99"]

        for tick in range(len(ticker)):
            Stock = PortDash.Stock_Data(ticker[tick], SDate, EDate)
            fig.add_trace(go.Candlestick(x = Stock['Date'], open = Stock['Open'], high = Stock['High'], low = Stock['Low'], 
                                     close = Stock[Metric], name = ticker[tick], 
                                     increasing_line_color = increase_colour[tick], 
                                     increasing_fillcolor = increase_colour[tick],
                                     decreasing_line_color = decrease_colour[tick], 
                                     decreasing_fillcolor = decrease_colour[tick]))
        fig.update_layout(xaxis_rangeslider_visible=False)    

        fig.update_layout(title=dict(text='Candle Stick (' + Metric +  ') Price Chart ($)'), showlegend=True, 
                          legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                          margin=dict(t=100))
        st.plotly_chart(fig, use_container_width=True)

    else: 
        st.write("Please Select Plot Type.")



def Segmented_Plots(ticker, SDate, EDate, Metric, Type, key):
    import plotly.express as px
    import plotly.graph_objects as go  
    import PortDash
    import streamlit as st
    import pandas as pd

    fig = go.Figure()

    if Metric == 'Returns':
        title = ticker + ' Daily ' + Metric + ' (%)'
    elif Metric == 'Dividends':
        title = ticker + ' Dividends ($)'
    elif Metric == 'Volume':
        title = ticker + ' Daily ' + Metric + " (00000's)"
    else: 
        title = ticker + ' Daily ' + Metric + ' Price ($)'
    
    color = ['#6A097D', '#118A7E', '#FFB703']
    increase_colour = ["#23c22e", "#ba9a0d", "#45b8de"]
    decrease_colour = ["#f63b6a", '#9333ea', "#e90f99"]

    if Type == 'Line':
    
        Stock = PortDash.Stock_Data(ticker, SDate, EDate)
        fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Metric].round(2), mode = 'lines', name = ticker, 
                                line=dict(color=color[key - 1])))

        fig.update_layout(title=dict(text=title), showlegend=True, 
                    legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                    margin=dict(t=100))   
        st.plotly_chart(fig, use_container_width=True)

    elif Type == 'Bar':

        Stock = PortDash.Stock_Data(ticker, SDate, EDate)
        fig.add_trace(go.Bar(x = Stock["Date"], y = Stock[Metric].round(2), name = ticker, 
                            marker=dict(color=color[key - 1])))

        fig.update_layout(title=dict(text=title), showlegend=True, 
                          legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                          margin=dict(t=100))
        st.plotly_chart(fig, use_container_width=True)

    elif Type == 'Candle Stick':
        Stock = PortDash.Stock_Data(ticker, SDate, EDate)
        fig.add_trace(go.Candlestick(x = Stock['Date'], open = Stock['Open'], high = Stock['High'], low = Stock['Low'], 
                                     close = Stock[Metric], name = ticker,
                                     increasing_line_color = increase_colour[key -1], 
                                     increasing_fillcolor = increase_colour[key -1],
                                     decreasing_line_color = decrease_colour[key -1], 
                                     decreasing_fillcolor = decrease_colour[key -1]))
        fig.update_layout(xaxis_rangeslider_visible=False)    

        fig.update_layout(title=dict(text= ticker + ' Candle Stick (' + Metric +  ') Price Chart ($)'), showlegend=True, 
                          legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                          margin=dict(t=100))
        st.plotly_chart(fig, use_container_width=True)

    else: 
        st.write("Please Select Plot Type.")


def Unified_Descriptive_Stat(ticker, Metric, SDate, EDate):
    import pandas as pd
    import streamlit as st
    import PortDash

    if Metric == 'Returns':
        label = ' Daily ' + Metric 
        unit_format = "{x} %"        # Create a template string instead of evaluating x early
    elif Metric == 'Dividends':
        label = ' Daily ' + Metric 
        unit_format = "$ {x}"
    else: 
        label = ' Daily ' + Metric + ' Price' 
        unit_format = "$ {x}"
        
    Des = pd.DataFrame()
    pd.set_option('display.max_columns', None)
    for tick in ticker: 
        col_name = tick 
        Des[col_name] = PortDash.Stock_Data(tick, SDate, EDate)[Metric].describe().map(lambda x: f"{x:.2f}")
        col_idx = Des.columns.get_loc(col_name)
        Des.iloc[1:, col_idx] = Des.iloc[1:, col_idx].apply(lambda x: unit_format.replace("{x}", x))
        
    Des = Des.rename(index={"count": "Days"})
    st.dataframe(Des)

def Segmented_Descriptive_Stat(ticker, Metric, SDate, EDate):
    import pandas as pd
    import streamlit as st
    import PortDash

    if Metric == 'Returns':
        label = ' Daily ' + Metric 
        unit_format = "{x} %"        # Create a template string instead of evaluating x early
    elif Metric == 'Dividends':
        label = ' Daily ' + Metric 
        unit_format = "$ {x}"
    else: 
        label = ' Daily ' + Metric + ' Price' 
        unit_format = "$ {x}"
        
    Des = PortDash.Stock_Data(ticker, SDate, EDate)[Metric].describe().map(lambda x: f"{x:.2f}").to_frame()
    Des.rename(columns = {Des.columns[0]: ticker}, inplace = True)
    col_idx = Des.columns.get_loc(ticker)
    Des.iloc[1:, col_idx] = Des.iloc[1:, col_idx].apply(lambda x: unit_format.replace("{x}", x))
    Des = Des.rename(index={"count": "Days"})
    st.dataframe(Des)


def Tech_Analysis(Ticker, Indicator, Window):
    import datetime 
    from datetime import date, datetime
    import PortDash
    from dateutil.relativedelta import relativedelta
    import pandas as pd

    
    Sdate =  date.today() - relativedelta(years=3) - relativedelta(days=1)
    Edate = date.today() - relativedelta(days=1)

    hist_data = PortDash.Stock_Data(Ticker, Sdate, Edate)
    if Indicator == 'Simple Moving Average (SMA)':
        hist_data[Indicator + '_' + Window] = hist_data['Adj Close'].rolling(window = int(Window)).mean()
    elif Indicator == 'Exponential Moving Average (EMA)':
        hist_data[Indicator + '_' + Window] = hist_data['Adj Close'].ewm(span=int(Window), adjust = False).mean()
    else:
        hist_data['SMA_' + Window] = hist_data['Adj Close'].rolling(window = int(Window)).mean()
        hist_data['RollVol_' + Window] = hist_data['Adj Close'].rolling(window = int(Window)).std()    
        hist_data[Indicator + '_' + Window + '_' + 'Up'] = hist_data['SMA_' + Window] + 2*hist_data['RollVol_' + Window]
        hist_data[Indicator + '_' + Window + '_' + 'Down'] = hist_data['SMA_' + Window] - 2*hist_data['RollVol_' + Window]
    
    return hist_data


def Tech_Segmented_Plots(Ticker, SDate, EDate, Indicator, Window,  Type, key):
    import plotly.express as px
    import plotly.graph_objects as go  
    import PortDash
    import streamlit as st
    import pandas as pd

    fig = go.Figure()

    color = ['#6A097D', '#118A7E', '#FFB703']
    SMA_color = ['#FFDA0A', "#0A0AFF", '#63D55F']
    UB_LB_color = "#020200"
    increase_colour = ["#23c22e", "#ba9a0d", "#45b8de"]
    decrease_colour = ["#f63b6a", '#9333ea', "#e90f99"]

    Stock = PortDash.Tech_Analysis(Ticker, Indicator, Window)
    if Type == 'Line':
        
        if Indicator == 'Bollinger Bands (SMA)':
            
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock['Adj Close'].round(2), mode = 'lines', name = Ticker, 
                                line=dict(color= color[key - 1])))
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock['SMA_' + Window].round(2), mode = 'lines', name = 'SMA',
                                line=dict(color= SMA_color[key - 1])))
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Indicator + '_' + Window + '_' + 'Down'].round(2), mode = 'lines', name = Indicator + ' (Lower)',
                                line=dict(color= UB_LB_color)))
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Indicator + '_' + Window + '_' + 'Up'].round(2), mode = 'lines', name = Indicator + ' (Upper)',
                                line=dict(color= UB_LB_color)))
            

            fig.update_layout(title=dict(text = Ticker + ' (Adj Close): ' + Indicator), showlegend=True, 
                    legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                    margin=dict(t=100),
                    xaxis=dict(range=[SDate, EDate]))
            
            
        else:
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock['Adj Close'].round(2), mode = 'lines', name = Ticker, 
                                line=dict(color= color[key - 1])))
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Indicator + '_' + Window].round(2), mode = 'lines', name = Indicator,
                                line=dict(color= SMA_color[key - 1])))

            fig.update_layout(title=dict(text = Ticker + '(Adj Close): ' + Indicator), showlegend=True, 
                    legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                    margin=dict(t=100),
                    xaxis=dict(range=[SDate, EDate]))   
           
        
    else: 
        fig.add_trace(go.Candlestick(x = Stock['Date'], open = Stock['Open'], high = Stock['High'], low = Stock['Low'], 
                                     close = Stock['Adj Close'], name = Ticker,
                                     increasing_line_color = increase_colour[key -1], 
                                     increasing_fillcolor = increase_colour[key -1],
                                     decreasing_line_color = decrease_colour[key -1], 
                                     decreasing_fillcolor = decrease_colour[key -1]))

        if Indicator == 'Bollinger Bands (SMA)':
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock['SMA_' + Window].round(2), mode = 'lines', name = 'SMA',
                                line=dict(color= SMA_color[key - 1])))
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Indicator + '_' + Window + '_' + 'Down'].round(2), mode = 'lines', name = Indicator + ' (Lower)',
                                line=dict(color= UB_LB_color)))
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Indicator + '_' + Window + '_' + 'Up'].round(2), mode = 'lines', name = Indicator + ' (Upper)',
                                line=dict(color= UB_LB_color)))
            

            fig.update_layout(title=dict(text = Ticker + ' (Adj Close): ' + Indicator), showlegend=True, 
                    legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                    margin=dict(t=100),
                    xaxis=dict(range=[SDate, EDate]))
            fig.update_layout(xaxis_rangeslider_visible=False) 
            
        else:
            fig.add_trace(go.Scatter(x = Stock["Date"], y = Stock[Indicator + '_' + Window].round(2), mode = 'lines', name = Indicator,
                                line=dict(color= SMA_color[key - 1])))

            fig.update_layout(title=dict(text = Ticker + '(Adj Close): ' + Indicator), showlegend=True, 
                    legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                    margin=dict(t=100),
                    xaxis=dict(range=[SDate, EDate]))   
            fig.update_layout(xaxis_rangeslider_visible=False) 
    st.plotly_chart(fig, use_container_width=True)


def Stock_Columns(min_stock_number, Stock_Num, stock_columns, selected_stocks, ticker):
    import PortDash
    import streamlit as st

    for i in range(min_stock_number, min(Stock_Num + 1, min_stock_number + 4)):
        with stock_columns[i-min_stock_number]:
            selected_stocks[f"select_stock_{i}"] = st.selectbox(label = f"Select Stock {i}", 
                                                                options = PortDash.Stock_Tickers(),
                                                                key = f"stock_widget_{i}")
            ticker[f"select_stock_{i}"] = selected_stocks[f"select_stock_{i}"].split(("("))[-1].strip(")")


def Weights(Date, Stock_Num, Ticker, period):
    
    import datetime 
    from datetime import date, datetime
    from dateutil.relativedelta import relativedelta
    import numpy as np
    import pandas as pd
    from scipy.optimize import minimize
    import PortDash

    Edate = Date
    
    if period == '6 months':
        Sdate = Edate - relativedelta(months=6)
    elif period == '1 year':
        Sdate = Edate - relativedelta(years = 1)
    elif period == '2 years':
        Sdate = Edate - relativedelta(years = 2)

    List = list(Ticker.values())
    daily_mean_returns = np.zeros(Stock_Num)
    
    returns = pd.DataFrame()
    price_int = np.zeros(Stock_Num)
    for i in range(len(List)):
        price_int[i] =  PortDash.Stock_Data(List[i], Sdate, Edate)['Adj Close'].tolist()[-1]
        returns[List[i]] = np.log(1 + PortDash.Stock_Data(List[i], Sdate, Edate)['Returns']/100)
        daily_mean_returns[i] = returns[List[i]].mean()
        
    daily_covariance = returns.cov()
    daily_variance = np.diag(daily_covariance)

    annual_mean_returns = daily_mean_returns * 252
    
    annualised_covariance = daily_covariance * 252
    annualised_variance = np.diag(annualised_covariance)
    annualised_correlation = returns.corr()

    annualised_simple_mean_return = np.zeros(Stock_Num)


    Cov_Corr = [annualised_covariance, annualised_correlation] 

    for i in range(len(List)):
        annualised_simple_mean_return[i] = np.exp(annual_mean_returns[i] + (0.5*annualised_variance[i])) - 1

    rf = ((PortDash.Stock_Data('^IRX', Sdate, Edate)['Adj Close']).mean())/100
    annual_metrics = [List, annualised_simple_mean_return*100, 100*np.sqrt(annualised_variance)]
    
    def port_metrics(weights):
        weights = np.array(weights)
        p_return = np.dot(weights, annualised_simple_mean_return)
        p_vol = np.sqrt(np.dot(weights.T, np.dot(annualised_covariance, weights)))
        return p_return, p_vol
    
    def min_vol(weights):
        return port_metrics(weights)[1]
    
    def min_neg_sharpe_ratio(weights):
        p_return, p_vol = port_metrics(weights)
        sharpe = (p_return - rf)/p_vol
        return -sharpe

    equal_weights = np.ones(Stock_Num)/Stock_Num
    eq_weight_ret, eq_weight_risk = port_metrics(equal_weights)
    equal_weights_allocation = [equal_weights, eq_weight_ret, eq_weight_risk]

    bounds = tuple((0,1) for x in range(Stock_Num))  #no short selling
    init_guess =  np.ones(Stock_Num)/Stock_Num

    constraints_minvol = ({'type':'eq', 'fun': lambda w: np.sum(w) - 1})
    min_vol_opt = minimize(min_vol, init_guess, method = 'SLSQP', bounds = bounds, constraints=constraints_minvol)
    min_vol_ret, min_vol_risk = port_metrics(min_vol_opt.x)
    min_vol_allocation = [min_vol_opt.x, min_vol_ret, min_vol_risk]

    constraints_maxSR = ({'type':'eq', 'fun': lambda w: np.sum(w) - 1})
    max_sharpe_opt = minimize(min_neg_sharpe_ratio, init_guess, method='SLSQP', bounds=bounds, constraints=constraints_maxSR)
    max_sharpe_ret, max_sharpe_risk = port_metrics(max_sharpe_opt.x)
    max_sharpe_allocation = [max_sharpe_opt.x, max_sharpe_ret, max_sharpe_risk]

    max_possible_return = max(annualised_simple_mean_return)
    target_returns = np.linspace(min_vol_ret, max_possible_return, 200)
    target_returns = np.append(target_returns, max_sharpe_ret)
    target_returns = np.sort(target_returns)
    efficient_risks = []
    efficient_weights = []
    
    for target in target_returns:
        cons = ({'type': 'eq', 'fun': lambda w: np.sum(w) -1}, {'type': 'eq', 'fun': lambda w: port_metrics(w)[0] - target})
        result = minimize(min_vol, init_guess, method = 'SLSQP', bounds = bounds, constraints= cons)
        if result.success:
            efficient_risks.append(round(result.fun*100,2))
            efficient_weights.append(result.x)
    Eff_Frontier = [efficient_weights, target_returns, efficient_risks]

    return annual_metrics, equal_weights_allocation, min_vol_allocation, max_sharpe_allocation, Eff_Frontier, Cov_Corr, price_int


def Efficient_Frontier_Plot(Asset_Allocation, Weights, preferred_risk):
    import plotly.express as px
    import plotly.graph_objects as go
    import numpy as np
    import PortDash

    
    equal_weights, eq_weight_ret, eq_weight_risk = Weights[1]
    min_vol_weights, min_vol_ret, min_vol_risk = Weights[2]
    max_sharpe_weights, max_sharpe_ret, max_sharpe_risk = Weights[3]
    efficient_weights, target_returns, efficient_risks = Weights[4]
    tick, returns, risk = Weights[0]
    

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=efficient_risks,y=(target_returns*100).round(2),
                             mode='lines', line=dict(color='dimgray', width=3, dash='dash'),
                             name='Efficient Frontier', 
                             hovertemplate = "<br>Risk: %{x}%<br>Return: %{y}%<extra></extra>"))
    fig.add_trace(go.Scatter(x=risk.round(2), y=returns.round(2),mode='markers', 
                            marker=dict(color='black', size=12, symbol='circle'), text = tick, 
                            name = 'Stocks', 
                            hovertemplate = "<b>%{text}</b><br>Risk: %{x}%<br>Return: %{y}%<extra></extra>", 
                            line=dict(color='black', width=1)))


    if Asset_Allocation == 'Equal Allocation':
        fig.add_trace(go.Scatter(x=[(eq_weight_risk*100).round(2)], y=[(eq_weight_ret*100).round(2)],mode='markers', 
                            marker=dict(color='blue', size=12, symbol='circle'), 
                            name = 'Equal Weight Portfolio',
                            hovertemplate = "<b> Equal Weight </b><br>Risk: %{x}%<br>Return: %{y}%<extra></extra>", 
                            line=dict(color='black', width=1)))
        title = "<b>Efficient Frontier</b> with Equal Weight Portfolio."
        
    elif Asset_Allocation == 'Mean Variance (Max. Sharpe Ratio)':
        fig.add_trace(go.Scatter(x=[(max_sharpe_risk*100).round(2)], y=[(max_sharpe_ret*100).round(2)], mode='markers', 
                            marker=dict(color='blue', size=12, symbol='circle'), 
                            name = 'Maximum Sharpe Ratio Portfolio',
                            hovertemplate = "<b> Max.Sharpe Ratio </b><br>Risk: %{x}%<br>Return: %{y}%<extra></extra>", 
                            line=dict(color='black', width=1)))
        title = "<b>Efficient Frontier</b> with Maximum Sharpe Ratio Portfolio."
        
    elif Asset_Allocation == 'Mean Variance (Min. Variance)':
        fig.add_trace(go.Scatter(x=[(min_vol_risk*100).round(2)], y=[(min_vol_ret*100).round(2)],mode='markers', 
                            marker=dict(color='blue', size=12, symbol='circle'), 
                            name = 'Minimum Variance Portfolio',
                            hovertemplate = "<b> Min. Variance </b><br>Risk: %{x}%<br>Return: %{y}%<extra></extra>", 
                            line=dict(color='black', width=1)))
        title = "<b>Efficient Frontier</b> with Minimum Volatility Portfolio."
        
    elif Asset_Allocation == 'Efficient Frontier (Risk Preference)':
        x_risk = preferred_risk/100

        calc_ret = np.interp(x_risk*100, efficient_risks, target_returns) * 100

        fig.add_trace(go.Scatter(x=[x_risk*100], y=[(calc_ret).round(2)],mode='markers', 
                            marker=dict(color='blue', size=12, symbol='circle'), 
                            name = 'Risk Preference Portfolio',
                            hovertemplate = "<b> Preferred Risk Level </b><br>Risk: %{x}%<br>Return: %{y}%<extra></extra>", 
                            line=dict(color='black', width=1)))
        
        title = "<b>Efficient Frontier</b> with Risk Preference Selection."
    
    fig.update_layout(title=title,
                      xaxis=dict(title="Annualized Volatility (Risk) (%)", range=[0, max(max(efficient_risks), max(risk)) * 2]), 
                      yaxis=dict(title="Expected Annualized Return (%)", range=[min(min(target_returns), min(returns)) * 2, max(max(returns),max(target_returns*100)) * 1.25]),
                      legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=" "),
                      margin=dict(t=80))
    
    return fig

def Corr_Matrix(weights):
    import plotly.express as px
    import plotly.graph_objects as go
    import PortDash
    
    Corr = weights[5][1]
    fig = px.imshow(round(Corr,2), text_auto = True, color_continuous_scale='RdBu', title='Correlaton Matrix')
    return fig

def PortFolio_Construction(Asset_Allocation, Date, Ticker, period, Weights, prefered_risk):
    
    import PortDash
    import datetime 
    from datetime import date, datetime
    from dateutil.relativedelta import relativedelta
    import numpy as np
    import pandas as pd
    import plotly.express as px
    
    Edate = Date
    
    if period == '6 months':
        Sdate = Edate - relativedelta(months=6)
    elif period == '1 year':
        Sdate = Edate - relativedelta(years = 1)
    elif period == '2 years':
        Sdate = Edate - relativedelta(years = 2)

    equal_weights, eq_weight_ret, eq_weight_risk = Weights[1]
    min_vol_weights, min_vol_ret, min_vol_risk = Weights[2]
    max_sharpe_weights, max_sharpe_ret, max_sharpe_risk = Weights[3]
    efficient_weights, target_returns, efficient_risks = Weights[4]
    tick, returns, risk = Weights[0]
    Corr = Weights[5][1]

    List = list(Ticker.values())
    returns = pd.DataFrame()

    Returns = pd.DataFrame()
    Returns['Ticker'] = List
    Stock_Returns = []
    
    for i in range(len(List)):
        returns[i] = (PortDash.Stock_Data(List[i], Sdate, Edate)['Returns'])/100
        Stock_Returns.append((PortDash.Stock_Data(List[i], Sdate, Edate)['Returns']).tolist()[-1])


    if Asset_Allocation == 'Equal Allocation':
        weight = equal_weights
        
    elif Asset_Allocation == 'Mean Variance (Max. Sharpe Ratio)':
        weight = max_sharpe_weights
    
    elif Asset_Allocation == 'Mean Variance (Min. Variance)':
        weight = min_vol_weights

    elif Asset_Allocation == 'Efficient Frontier (Risk Preference)':
        idx =  efficient_risks.index(prefered_risk)
        weight = efficient_weights[idx]   

    Returns['Returns (%)'] = Stock_Returns
    Returns['Weight (%)'] = weight
    Returns['Weighted Returns (%)'] = Returns['Returns (%)'] * Returns['Weight (%)']
    Returns['Weight (%)'] = round(Returns['Weight (%)']  * 100,2)

    Return = round(Returns['Weighted Returns (%)'].sum(), 4)
    Returns_Cov = returns.cov()
    Variance = np.dot(weight.T, np.dot(Returns_Cov, weight))
    Volatility = round(np.sqrt(Variance) * 100,4) 
    
    Return_Details = pd.DataFrame()
    Return_Details.index = ['Returns (%)', 'Volatility (%)']
    Return_Details['Metrics (%)'] = [Return, Volatility]
   
    fig = px.bar(Return_Details, x = Return_Details.index, y = 'Metrics (%)', title = "Portfolio Daily Risk-Return (%)")
    fig.update_layout(xaxis_title="", showlegend=True, legend=dict(x = 1.02, y= 1, xanchor='left',yanchor='top'))
    fig.update_traces(textposition="outside", cliponaxis=False)
    
    fig.update_traces(marker_color = ['#6A097D', "#11097D"])

    fig_1 = px.pie(values=Returns['Weight (%)'], names=Returns['Ticker'], title='Portfolio Composition')
    return Returns.round(3), Return_Details.T, fig, fig_1


def hist_port_perform(Asset_Allocation, Weights, Date, Stock_Num, Ticker,  prefered_risk):
    
    import PortDash
    import datetime 
    from datetime import date, datetime
    from dateutil.relativedelta import relativedelta
    import numpy as np
    import pandas as pd
    
    
    Edate = Date
    
    Sdate = Edate - relativedelta(years = 3)

    equal_weights, eq_weight_ret, eq_weight_risk = Weights[1]
    min_vol_weights, min_vol_ret, min_vol_risk = Weights[2]
    max_sharpe_weights, max_sharpe_ret, max_sharpe_risk = Weights[3]
    efficient_weights, target_returns, efficient_risks = Weights[4]
    tick, returns, risk = Weights[0]
    Corr = Weights[5][1]
    Cov = Weights[5][0]

    if Asset_Allocation == 'Equal Allocation':
        weight = equal_weights
        
    elif Asset_Allocation == 'Mean Variance (Max. Sharpe Ratio)':
        weight = max_sharpe_weights
    
    elif Asset_Allocation == 'Mean Variance (Min. Variance)':
        weight = min_vol_weights

    elif Asset_Allocation == 'Efficient Frontier (Risk Preference)':
        idx =  efficient_risks.index(prefered_risk)
        weight = efficient_weights[idx]   

    List = list(Ticker.values())
    weighted_returns = pd.DataFrame()

    Returns = pd.DataFrame()
    
    
    for i in range(len(List)):
        weighted_returns['Date'] = PortDash.Stock_Data(List[i], Sdate, Edate)['Date']
        weighted_returns[i] = (PortDash.Stock_Data(List[i], Sdate, Edate)['Returns']/100) * weight[i] 
       
    weighted_returns['Portfolio_Returns'] = weighted_returns.drop(columns = ['Date']).sum(axis = 1)
    port_ret = weighted_returns[['Date', 'Portfolio_Returns']]
    port_ret['Market Returns'] = PortDash.Stock_Data('^GSPC', Sdate, Edate)['Adj Close'].pct_change()
    port_ret['RiskFreeRate'] = (PortDash.Stock_Data('^IRX', Sdate, Edate)['Adj Close']/(100 * 252))
    port_ret['Excess_MktRet'] = port_ret['Market Returns'] - port_ret['RiskFreeRate']
    port_ret['Excess_PortRet'] = port_ret['Portfolio_Returns'] - port_ret['RiskFreeRate']
    
    port_ret['Rolling Vol'] = port_ret['Portfolio_Returns'].rolling(window = 252).std() * np.sqrt(252)
    port_ret['Sharpe Ratio'] = (port_ret['Portfolio_Returns'] - port_ret['RiskFreeRate'])/(port_ret['Rolling Vol'])
    
    port_ret['Rolling Var Excess MktRet'] = port_ret['Excess_MktRet'].rolling(window = 252).var()
    port_ret['Rolling Cov Mkt Port'] = port_ret['Excess_MktRet'].rolling(window = 252).cov(port_ret['Excess_PortRet'])
    port_ret['Beta'] = port_ret['Rolling Cov Mkt Port']/port_ret['Rolling Var Excess MktRet']
    port_ret['Treynor Ratio'] = (port_ret['Portfolio_Returns'] - port_ret['RiskFreeRate'])/port_ret['Beta']
    port_ret['Rolling Vol'] = port_ret['Rolling Vol'] * 100
    port_ret['Expected Annual Return'] = port_ret['Portfolio_Returns'].rolling(window = 252).mean() * 252

    return port_ret, Cov

def Plots(Asset_Allocation, Performance_DF, Date, period, Type, Metric, prefered_risk):
    
    import plotly.express as px
    import plotly.graph_objects as go 
    from dateutil.relativedelta import relativedelta
    
    weighted_returns = Performance_DF
    
    Edate = Date
    
    if period == '6 months':
        Sdate = Edate - relativedelta(months=6)
    elif period == '1 year':
        Sdate = Edate - relativedelta(years = 1)
    elif period == '2 years':
        Sdate = Edate - relativedelta(years = 2)


    fig = go.Figure()

    title = 'Historical ' + Metric + ' over ' + period + ' period.' 
    
    if Metric == 'Portfolio Daily Returns (%)':

        if Type == 'Line':
            fig.add_trace(go.Scatter(x = weighted_returns["Date"], y = weighted_returns["Portfolio_Returns"].round(2), 
                                     mode = 'lines', name = Asset_Allocation + ' Portfolio'))

        elif Type == 'Bar':
            fig.add_trace(go.Bar(x =  weighted_returns["Date"], y = weighted_returns["Portfolio_Returns"].round(2), 
                                 name = Asset_Allocation + ' Portfolio'))
    
    elif Metric == 'Portfolio 1 Year Rolling Volatility (%)':

        if Type == 'Line':
            fig.add_trace(go.Scatter(x = weighted_returns["Date"], y = weighted_returns["Rolling Vol"].round(2), 
                                     mode = 'lines', name = Asset_Allocation + ' Portfolio'))

        elif Type == 'Bar':
            fig.add_trace(go.Bar(x =  weighted_returns["Date"], y = weighted_returns["Rolling Vol"].round(2), 
                                 name = Asset_Allocation + ' Portfolio'))
    
    elif Metric == 'Portfolio 1 Year Rolling Beta':
        if Type == 'Line':
                fig.add_trace(go.Scatter(x = weighted_returns["Date"], y = weighted_returns["Beta"].round(2), 
                                         mode = 'lines', name = Asset_Allocation + ' Portfolio'))

        elif Type == 'Bar':
            fig.add_trace(go.Bar(x =  weighted_returns["Date"], y = weighted_returns["Beta"].round(2), 
                                 name = Asset_Allocation + ' Portfolio'))
            
    elif Metric == 'Portfolio Daily Sharpe Ratio':
        if Type == 'Line':
            fig.add_trace(go.Scatter(x = weighted_returns["Date"], y = weighted_returns["Sharpe Ratio"].round(2), 
                                     mode = 'lines', name = Asset_Allocation + ' Portfolio'))

        elif Type == 'Bar':
            fig.add_trace(go.Bar(x =  weighted_returns["Date"], y = weighted_returns["Sharpe Ratio"].round(2), 
                                 name = Asset_Allocation + ' Portfolio'))

    elif Metric == 'Portfolio Daily Treynor Ratio':
        if Type == 'Line':
            fig.add_trace(go.Scatter(x = weighted_returns["Date"], y = weighted_returns["Treynor Ratio"].round(2), 
                                     mode = 'lines', name = Asset_Allocation + ' Portfolio'))

        elif Type == 'Bar':
            fig.add_trace(go.Bar(x =  weighted_returns["Date"], y = weighted_returns["Treynor Ratio"].round(2), 
                                 name = Asset_Allocation + ' Portfolio'))

    fig.update_layout(title=dict(text=title), showlegend=True, 
                          legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="right", x=1.0, title_text=""),
                          margin=dict(t=100), xaxis=dict(range=[Sdate, Edate]))
    
    return fig

def Performance_Stats(Performance_DF):
    
    import pandas as pd
    X = Performance_DF[0].iloc[-1]
    Stats = pd.DataFrame()

    Stats['Daily Portfolio Returns (%)'] = [round(X['Portfolio_Returns']*100, 2)]
    Stats['Rolling 1 Year Volatility (%)'] = [X['Rolling Vol'].round(2)]
    Stats['Sharpe Ratio (Daily)'] = [X['Sharpe Ratio'].round(2)]
    Stats['Treynor Ratio (Daily)'] = [X['Treynor Ratio'].round(2)]
    Stats['1 Year Beta'] = [X['Beta'].round(2)]

    DF_Stats = Stats.T
    DF_Stats.rename(columns = {0: 'Metrics'}, inplace = True)

    return DF_Stats


def MonteCarlo_VaR(days, computed_weights, Asset_Allocation, Date, period, prefered_risk):

    import pandas as pd
    import numpy as np
    import plotly.graph_objects as go
    from scipy.stats import gaussian_kde

    np.random.seed(3)

    Date = pd.to_datetime('2026-02-02')
    Stock_Num = 3
    Ticker = {0:'AAPL', 1:'AMZN', 2:'MSFT'}
    period = '6 months'
    prefered_risk = None
    Asset_Allocation = 'Equal Allocation'
    steps = days


    computed_weights = Weights(Date, Stock_Num, Ticker, period)
    expected_returns = computed_weights[0][2]/100  #expected mean
    annualised_covariance = computed_weights[5][0]

    equal_weights, eq_weight_ret, eq_weight_risk = computed_weights[1]
    min_vol_weights, min_vol_ret, min_vol_risk = computed_weights[2]
    max_sharpe_weights, max_sharpe_ret, max_sharpe_risk = computed_weights[3]
    efficient_weights, target_returns, efficient_risks = computed_weights[4]
    int_price = computed_weights[6]

    if Asset_Allocation == 'Equal Allocation':
            weight = equal_weights
            
    elif Asset_Allocation == 'Mean Variance (Max. Sharpe Ratio)':
            weight = max_sharpe_weights
        
    elif Asset_Allocation == 'Mean Variance (Min. Variance)':
            weight = min_vol_weights

    elif Asset_Allocation == 'Efficient Frontier (Risk Preference)':
            idx =  efficient_risks.index(prefered_risk)
            weight = efficient_weights[idx]

    initial_cash = 10000
    cash_allocation = initial_cash * weight
    units_bought = cash_allocation/int_price


    L = np.linalg.cholesky(annualised_covariance)
    dt = 1/252
    paths = 5000

    uncorrelated_shocks = np.random.normal(0,1,size = (steps, Stock_Num, paths))
    correlated_shocks = np.einsum('ij, tjk->tik', L, uncorrelated_shocks )

    prices = np.zeros((steps + 1, Stock_Num, paths))
    prices[0] = int_price[:, np.newaxis]

    variances = np.diag(annualised_covariance)
    drift = (expected_returns - 0.5 * variances)[:, np.newaxis] * dt

    for t in range(1, steps + 1):
        diffusion = correlated_shocks[t - 1] * np.sqrt(dt)
        prices[t] = prices[t - 1] * np.exp(drift + diffusion)

    portfolio_value = np.einsum('a,tap->tp', units_bought, prices)

    initial_value = portfolio_value[0, :] 
    final_value = portfolio_value[-1, :] 

    # Distribution of percentage portfolio returns at Day 252
    portfolio_returns = (final_value - initial_value) / initial_value

    mean_returns = portfolio_returns.mean() * 100
    var_95 = np.percentile(portfolio_returns, 5) * 100
    var_99 = np.percentile(portfolio_returns, 1) * 100

    ES_95 = np.mean(portfolio_returns[portfolio_returns <= var_95/100]) * 100
    ES_99 = np.mean(portfolio_returns[portfolio_returns <= var_99/100]) * 100


    returns_smooth = np.linspace((portfolio_returns*100).min(), (portfolio_returns*100).max(), 500)
    kde = gaussian_kde(portfolio_returns*100)
    prob_density = kde(returns_smooth)



    fig = go.Figure()

    # Add the smooth density curve with area shading under the line
    fig.add_trace(go.Scatter(x=returns_smooth, y=prob_density,
        mode='lines', name='Probability Density', line=dict(color='#3498db', width=3),
        fill='tozeroy',  # Shades the area underneath the curve
        fillcolor='rgba(52, 152, 219, 0.15)',
        hovertemplate='Return: %{x:.2f}%<br>Density: %{y:.4f}<extra></extra>',
        showlegend = True
    ))

    metric_lines = [
        {"val": mean_returns, "color": "#2ecc71", "dash": "solid", "name": f"Mean Return ({mean_returns:.2f}%)"},
        {"val": var_95, "color": "#e67e22", "dash": "dash", "name": f"95% VaR ({var_95:.2f}%)"},
        {"val": var_99, "color": "#e74c3c", "dash": "dash", "name": f"99% VaR ({var_99:.2f}%)"},
        {"val": ES_95, "color": "#d35400", "dash": "dot", "name": f"95% ES ({ES_95:.2f}%)"},
        {"val": ES_99, "color": "#c0392b", "dash": "dot", "name": f"99% ES ({ES_99:.2f}%)"}
    ]

    for line in metric_lines:
        # This adds the line styling and numbers strictly OUTSIDE the plot in the legend
        fig.add_trace(go.Scatter(
            x=[None], y=[None],
            mode='lines',
            name=line["name"], # e.g., "95% VaR: -12.43%"
            line=dict(color=line["color"], width=2.5, dash=line["dash"]),
            showlegend=True
        ))
        
        # This draws the clean vertical line inside the plot without any text labels
        fig.add_vline(
            x=line["val"],
            line_width=2.5,
            line_dash=line["dash"],
            line_color=line["color"]
        )

    # 5. Clean up layout styling
    fig.update_layout(
        title=dict(
            text='Smooth Probability Density of Monte Carlo Portfolio Returns over ' + str(days) + ' days.',
            x=0.5,
            font=dict(size=16)
        ),
        xaxis_title='Final Portfolio Return (%)',
        yaxis_title='Probability Density',
        template='plotly_white',
        hovermode='x unified',
        showlegend=True
    )

    fig.update_layout(
        legend=dict(
            orientation="v",        # Stacked vertically
            yanchor="top",          
            y=0.99,                 # Align with the top of your chart
            xanchor="left",         
            x=0.75,                 # 1.02 pushes the entire box outside the right-side plot axis
            bordercolor="#e2e8f0",  # Clean border
            borderwidth=1
        )
    )

    Stats = pd.DataFrame()

    Stats['Mean Returns (%)'] = [round(mean_returns,2)]
    Stats['95th Percentile VaR (%)'] = [round(var_95,2)]
    Stats['99th Percentile VaR (%)'] = [round(var_99,2)]
    Stats['95th Percentile ES (%)'] = [round(ES_95,2)]
    Stats['99th Percentile ES (%)'] = [round(ES_99,2)]

    DF_Stats = Stats.T
    DF_Stats.rename(columns = {0: 'Metrics'}, inplace = True)
    return DF_Stats, fig