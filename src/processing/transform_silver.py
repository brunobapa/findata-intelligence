import pandas as pd
import os
import glob

def process_to_silver():
    """
    Limpa e padroniza os dados da camada Bronze para a Silver.
    """
    input_dir = "data/bronze"
    output_dir = "data/silver"
    os.makedirs(output_dir, exist_ok=True)
    
    files = glob.glob(f"{input_dir}/*.csv")
    
    for file in files:
        df = pd.read_csv(file)
        
        # Padronização de colunas
        df.columns = [col.lower().replace(" ", "_") for col in df.columns]
        
        # Conversão de tipos
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'])
        
        # Remoção de duplicatas e valores nulos em colunas críticas
        df = df.dropna(subset=['close', 'date'])
        
        # Seleção de colunas relevantes
        cols_to_keep = ['date', 'open', 'high', 'low', 'close', 'volume', 'ticker']
        df = df[cols_to_keep]
        
        ticker = df['ticker'].iloc[0]
        filename = f"{ticker}_clean.parquet"
        path = os.path.join(output_dir, filename)
        
        # Salvar em Parquet para melhor performance
        df.to_parquet(path, index=False)
        print(f"Dados limpos de {ticker} salvos em {path}")

if __name__ == "__main__":
    process_to_silver()
