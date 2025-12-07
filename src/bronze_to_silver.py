import duckdb
import os

def process_bronze_to_silver():
    # Caminhos absolutos dentro do Docker
    input_path = '/opt/airflow/data/bronze/car_prices.csv'
    output_dir = '/opt/airflow/data/silver'
    output_path = f'{output_dir}/car_prices_silver.parquet'

    # Garante que a pasta de saida existe
    os.makedirs(output_dir, exist_ok=True)

    print(f"Lendo dados de: {input_path}")
    
    # Conecta ao DuckDB em memoria
    con = duckdb.connect()

    # Query para limpar os dados e tratar a data chata
    # O substring pega 'Dec 16 2014' ignorando o dia da semana e hora
    query = f"""
        COPY (
            SELECT 
                make, 
                model, 
                trim, 
                body, 
                transmission, 
                state,
                try_cast(condition AS DOUBLE) as condition,
                try_cast(odometer AS DOUBLE) as odometer,
                try_cast(mmr AS DOUBLE) as mmr,
                try_cast(sellingprice AS DOUBLE) as sellingprice,
                -- Tratamento da Data: Pega do caractere 5 ate o 15 (ex: 'Dec 16 2014')
                try_strptime(substring(saledate, 5, 11), '%b %d %Y') as sale_date,
                year
            FROM read_csv('{input_path}', header=True, auto_detect=True, ignore_errors=True)
            WHERE sellingprice IS NOT NULL 
              AND sale_date IS NOT NULL
        ) TO '{output_path}' (FORMAT 'PARQUET');
    """

    con.execute(query)
    print(f"Dados salvos com sucesso em: {output_path}")

if __name__ == "__main__":
    process_bronze_to_silver()