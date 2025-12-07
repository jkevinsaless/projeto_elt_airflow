import shutil, os
from utils import load_config, ensure_dirs


def extract_to_bronze(filename=None):
    cfg = load_config()
    ensure_dirs(cfg)
    src = filename or cfg['paths']['raw_input']
    dst = os.path.join(cfg['paths']['bronze_dir'], os.path.basename(src))
    shutil.copy(src, dst)
    return dst


if __name__=='__main__':
    print(extract_to_bronze())