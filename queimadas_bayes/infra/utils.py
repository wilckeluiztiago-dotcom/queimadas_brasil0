import numpy as np
import time
from functools import wraps

def cronometrar(func):
    """Decorador para medir o tempo de execução de funções."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fim = time.time()
        duracao = fim - inicio
        print(f"Função '{func.__name__}' executada em {duracao:.4f} segundos.")
        return resultado
    return wrapper

def garantir_diretorio(caminho):
    """Garante que um diretório existe."""
    import os
    if not os.path.exists(caminho):
        os.makedirs(caminho)

def salvar_json(dados, caminho):
    import json
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
