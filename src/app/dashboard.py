import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import os

st.set_page_config(page_title="FinData Intelligence", layout="wide")

def load_data():
    path = "data/gold/market_insights.parquet"
    if os.path.exists(path):
        return pd.read_parquet(path)
    return None

def main():
    st.title("📊 FinData Intelligence Dashboard")
    st.markdown("### Engenharia de Dados Aplicada ao Mercado Financeiro")
    
    df = load_data()
    
    if df is None:
        st.error("Dados não encontrados. Execute o pipeline primeiro.")
        return

    # Sidebar
    tickers = df['ticker'].unique()
    selected_ticker = st.sidebar.selectbox("Selecione o Ativo", tickers)
    
    ticker_df = df[df['ticker'] == selected_ticker].sort_values('date')
    
    # Métricas Principais
    last_price = ticker_df['close'].iloc[-1]
    prev_price = ticker_df['close'].iloc[-2]
    change = (last_price / prev_price - 1) * 100
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Preço Atual", f"R$ {last_price:.2f}", f"{change:.2f}%")
    col2.metric("Volatilidade (21d)", f"{ticker_df['volatility_21d'].iloc[-1]*100:.2f}%")
    col3.metric("RSI (14)", f"{ticker_df['rsi'].iloc[-1]:.2f}")
    col4.metric("Retorno Acumulado", f"{ticker_df['cumulative_return'].iloc[-1]*100:.2f}%")

    # Gráfico de Preço e Médias Móveis
    st.subheader(f"Análise de Preço - {selected_ticker}")
    fig_price = go.Figure()
    fig_price.add_trace(go.Scatter(x=ticker_df['date'], y=ticker_df['close'], name='Preço de Fechamento'))
    fig_price.add_trace(go.Scatter(x=ticker_df['date'], y=ticker_df['sma_20'], name='SMA 20', line=dict(dash='dash')))
    fig_price.add_trace(go.Scatter(x=ticker_df['date'], y=ticker_df['sma_50'], name='SMA 50', line=dict(dash='dot')))
    st.plotly_chart(fig_price, use_container_width=True)

    # Gráfico de Volatilidade e Retornos
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("Distribuição de Retornos Diários")
        fig_dist = px.histogram(ticker_df, x="daily_return", nbins=50, title="Histograma de Retornos")
        st.plotly_chart(fig_dist, use_container_width=True)
        
    with col_right:
        st.subheader("Bandas de Bollinger")
        fig_bb = go.Figure()
        fig_bb.add_trace(go.Scatter(x=ticker_df['date'], y=ticker_df['bb_high'], name='BB High', line=dict(color='rgba(173, 216, 230, 0.5)')))
        fig_bb.add_trace(go.Scatter(x=ticker_df['date'], y=ticker_df['close'], name='Preço', fill='tonexty'))
        fig_bb.add_trace(go.Scatter(x=ticker_df['date'], y=ticker_df['bb_low'], name='BB Low', line=dict(color='rgba(173, 216, 230, 0.5)')))
        st.plotly_chart(fig_bb, use_container_width=True)

if __name__ == "__main__":
    main()
