# FinData Intelligence: Advanced Data Engineering for Finance

![Medallion Architecture Diagram](./findata-intelligence_medallion_architecture.png)

Este projeto é uma plataforma de Engenharia de Dados de ponta a ponta focada no mercado financeiro. Ele consolida conceitos avançados de arquitetura de dados, processamento distribuído (simulado) e análise quantitativa para transformar dados brutos em insights acionáveis.

## Visão Geral da Arquitetura

O projeto utiliza a **Medallion Architecture** para garantir a qualidade e a linhagem dos dados, dividindo o pipeline em três camadas distintas:

*   **Bronze (Raw):** Responsável pela ingestão de dados brutos diretamente da API do Yahoo Finance. Os dados são armazenados em formato CSV, preservando a integridade original.
*   **Silver (Cleaned):** Nesta camada, os dados brutos são limpos, padronizados e enriquecidos. Esquemas são validados e os dados são convertidos para o formato Parquet, otimizado para leitura e processamento analítico.
*   **Gold (Business/Analytics):** A camada Gold contém dados agregados e transformados, prontos para consumo por aplicações de negócio e dashboards. Aqui são calculados indicadores técnicos e métricas de performance financeira.

## Tecnologias Utilizadas

| Categoria           | Tecnologia           | Versão (Exemplo) | Descrição                                                                                             |
| :------------------ | :------------------- | :--------------- | :---------------------------------------------------------------------------------------------------- |
| **Linguagem**       | Python               | 3.9+             | Linguagem principal para desenvolvimento do pipeline e scripts de análise.                            |
| **Manipulação Dados** | Pandas               | 1.4.x            | Para manipulação e análise de dados tabulares.                                                        |
|                     | NumPy                | 1.22.x           | Suporte a operações numéricas de alta performance.                                                    |
| **Armazenamento**   | Parquet              | (via Pandas/PyArrow) | Formato de arquivo colunar otimizado para armazenamento e recuperação eficiente de grandes volumes de dados. |
|                     | DuckDB (opcional)    | 0.5.x            | Banco de dados OLAP in-process para queries SQL rápidas e análise local.                              |
| **Indicadores Técnicos** | `ta` (Technical Analysis Library) | 0.9.x            | Biblioteca para cálculo de indicadores financeiros como RSI, Bollinger Bands, etc.                     |
| **Visualização**    | Streamlit            | 1.10.x           | Para construção de dashboards interativos e aplicações web de dados.                                   |
|                     | Plotly               | 5.8.x            | Para criação de gráficos interativos e visualizações de dados avançadas.                              |
| **Qualidade/Testes** | Pytest               | 7.1.x            | Framework para testes unitários e de integração, garantindo a qualidade dos dados e do código.        |

## Funcionalidades Principais

*   **Pipeline Automatizado:** Extração e processamento de dados para múltiplos ativos financeiros (Ações, Fundos de Investimento Imobiliário - FIIs, Criptomoedas).
*   **Engine de Analytics:** Cálculo de uma variedade de indicadores técnicos e métricas de performance, incluindo:
    *   Médias Móveis Simples (SMA 20/50)
    *   Índice de Força Relativa (RSI)
    *   Bandas de Bollinger
    *   Volatilidade Anualizada e Retornos Acumulados
*   **Dashboard Interativo:** Visualização em tempo real dos indicadores e performance dos ativos através de uma aplicação Streamlit, permitindo aos usuários explorar os dados de forma dinâmica.

## Como Executar

Para configurar e executar o projeto localmente, siga os passos abaixo:

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/brunobapa/findata-intelligence.git
    cd findata-intelligence
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: `venv\Scripts\activate`
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o Pipeline completo (camadas Bronze, Silver, Gold):**
    ```bash
    # Extração (Bronze)
    python src/ingestion/extract_yfinance.py

    # Transformação (Silver)
    python src/processing/transform_silver.py

    # Analytics (Gold)
    python src/processing/analytics_gold.py
    ```

5.  **Inicie o Dashboard Interativo:**
    ```bash
    streamlit run src/app/dashboard.py
    ```
    Após executar o comando, o dashboard será aberto automaticamente no seu navegador padrão.

## Autor

**Bruno Almeida**
Engenheiro de Dados focado em soluções escaláveis e análise de mercado.

Este projeto foi desenvolvido para fins educacionais e de portfólio, demonstrando competências técnicas em Engenharia de Dados e Finanças Quantitativas.

## Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo `LICENSE` para mais detalhes.
