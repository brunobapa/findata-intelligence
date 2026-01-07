import yfinance as yf
import pandas as pd
import os
from datetime import datetime, timedelta

def fetch_stock_data(tickers, period="1y", interval="1d"):
    """
    Extrai dados históricos do Yahoo Finance e salva na camada Bronze.
    """
    print(f"Iniciando extração para: {tickers}")
    
    output_dir = "data/bronze"
    os.makedirs(output_dir, exist_ok=True)
    
    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            df = stock.history(period=period, interval=interval)
            
            if df.empty:
                print(f"Aviso: Nenhum dado encontrado para {ticker}")
                continue
                
            df.reset_index(inplace=True)
            df['ticker'] = ticker
            df['extracted_at'] = datetime.now().isoformat()
            
            filename = f"{ticker}_raw.csv"
            path = os.path.join(output_dir, filename)
            df.to_csv(path, index=False)
            print(f"Dados de {ticker} salvos em {path}")
            
        except Exception as e:
            print(f"Erro ao extrair {ticker}: {e}")

if __name__ == "__main__":
    # Exemplo de ativos brasileiros e internacionais
    assets = ["PETR4.SA", "VALE3.SA", "AAPL", "BTC-USD"]
    fetch_stock_data(assets)
