import pandas as pd
import os
import glob
from ta.volatility import BollingerBands
from ta.trend import MACD, SMAIndicator
from ta.momentum import RSIIndicator

def generate_gold_insights():
    """
    Calcula indicadores financeiros e gera a camada Gold.
    """
    input_dir = "data/silver"
    output_dir = "data/gold"
    os.makedirs(output_dir, exist_ok=True)
    
    files = glob.glob(f"{input_dir}/*.parquet")
    
    all_data = []
    
    for file in files:
        df = pd.read_parquet(file)
        df = df.sort_values('date')
        
        # Cálculo de Indicadores Técnicos
        # 1. Médias Móveis (SMA 20 e 50)
        df['sma_20'] = SMAIndicator(close=df['close'], window=20).sma_indicator()
        df['sma_50'] = SMAIndicator(close=df['close'], window=50).sma_indicator()
        
        # 2. RSI (Relative Strength Index)
        df['rsi'] = RSIIndicator(close=df['close'], window=14).rsi()
        
        # 3. Bollinger Bands
        indicator_bb = BollingerBands(close=df['close'], window=20, window_dev=2)
        df['bb_high'] = indicator_bb.bollinger_hband()
        df['bb_low'] = indicator_bb.bollinger_lband()
        
        # 4. Retornos Diários e Acumulados
        df['daily_return'] = df['close'].pct_change()
        df['cumulative_return'] = (1 + df['daily_return']).cumprod() - 1
        
        # 5. Volatilidade (Janela de 21 dias úteis)
        df['volatility_21d'] = df['daily_return'].rolling(window=21).std() * (252**0.5)
        
        all_data.append(df)
        
    if all_data:
        final_df = pd.concat(all_data)
        path = os.path.join(output_dir, "market_insights.parquet")
        final_df.to_parquet(path, index=False)
        print(f"Camada Gold gerada com sucesso em {path}")

if __name__ == "__main__":
    generate_gold_insights()
