FROM apache/airflow:2.9.1

USER airflow

# Copia o requirements.txt da sua pasta para dentro da imagem
COPY requirements.txt /requirements.txt

# Instala as bibliotecas listadas no arquivo
RUN pip install --no-cache-dir -r /requirements.txt