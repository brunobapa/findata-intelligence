# 📊 FinData Intelligence: Advanced Data Engineering for Finance

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Este projeto é uma plataforma de **Engenharia de Dados de ponta a ponta** focada no mercado financeiro. Ele consolida conceitos avançados de arquitetura de dados, processamento distribuído (simulado) e análise quantitativa para transformar dados brutos em insights acionáveis.

---

## 🚀 Visão Geral da Arquitetura

O projeto utiliza a **Medallion Architecture** para garantir a qualidade e a linhagem dos dados:

1.  **Bronze (Raw):** Ingestão de dados brutos via API do Yahoo Finance em formato CSV.
2.  **Silver (Cleaned):** Limpeza, padronização de esquemas e conversão para formato **Parquet** (otimizado para leitura).
3.  **Gold (Business/Analytics):** Cálculo de indicadores técnicos (RSI, Bollinger Bands, Volatilidade) e métricas de performance.

### 🛠 Tecnologias Utilizadas
- **Linguagem:** Python
- **Manipulação de Dados:** Pandas, NumPy
- **Armazenamento:** Parquet, DuckDB (opcional para queries SQL rápidas)
- **Indicadores Técnicos:** Library `ta` (Technical Analysis Library)
- **Visualização:** Streamlit & Plotly
- **Qualidade:** Pytest para validação de dados

---

## 📈 Funcionalidades Principais

- **Pipeline Automatizado:** Extração de múltiplos ativos (Ações, FIIs, Cripto).
- **Engine de Analytics:**
  - Médias Móveis Simples (SMA 20/50).
  - Índice de Força Relativa (RSI).
  - Bandas de Bollinger.
  - Volatilidade Anualizada e Retornos Acumulados.
- **Dashboard Interativo:** Visualização em tempo real dos indicadores e performance dos ativos.

---

## 🛠 Como Executar

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Execute o Pipeline completo:**
   ```bash
   # Extração (Bronze)
   python src/ingestion/extract_yfinance.py
   
   # Transformação (Silver)
   python src/processing/transform_silver.py
   
   # Analytics (Gold)
   python src/processing/analytics_gold.py
   ```

3. **Inicie o Dashboard:**
   ```bash
   streamlit run src/app/dashboard.py
   ```

---

## 👨‍💻 Autor

**Bruno Almeida**
*Engenheiro de Dados focado em soluções escaláveis e análise de mercado.*

---
*Este projeto foi desenvolvido para fins educacionais e de portfólio, demonstrando competências técnicas em Engenharia de Dados e Finanças Quantitativas.*
