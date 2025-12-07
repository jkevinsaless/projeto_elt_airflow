import duckdb, os, yaml


def load_config(path='src/config.yaml'):
    import yaml
    with open(path) as f:
        return yaml.safe_load(f)


def duckdb_connect():
    # usa DuckDB em memória; se quiser persistir, passe database='my.db'
    return duckdb.connect(database=':memory:')


def ensure_dirs(cfg):
    for k in ('bronze_dir','silver_dir','gold_dir'):
        os.makedirs(cfg['paths'][k], exist_ok=True)