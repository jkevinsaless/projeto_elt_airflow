import duckdb
import os

def process_silver_to_gold():
    input_path = '/opt/airflow/data/silver/car_prices_silver.parquet'
    output_dir = '/opt/airflow/data/gold'
    output_path = f'{output_dir}/agregado_vendas_marca.parquet'

    os.makedirs(output_dir, exist_ok=True)

    print("Calculando KPIs (Gold)...")
    con = duckdb.connect()

    # Cria tabela Gold com KPIs de Negocio
    query = f"""
        COPY (
            SELECT
                make as marca,
                year as ano_fabricacao,
                COUNT(*) as total_vendas,              -- KPI 1: Volume
                ROUND(AVG(sellingprice), 2) as preco_medio_venda, -- KPI 2: Preço Médio
                ROUND(AVG(odometer), 0) as km_medio,   -- KPI 3: Estado de uso
                ROUND(SUM(sellingprice), 2) as receita_total
            FROM read_parquet('{input_path}')
            GROUP BY make, year
            ORDER BY total_vendas DESC
        ) TO '{output_path}' (FORMAT 'PARQUET');
    """

    con.execute(query)
    print(f"Tabela Gold gerada em: {output_path}")

if __name__ == "__main__":
    process_silver_to_gold()