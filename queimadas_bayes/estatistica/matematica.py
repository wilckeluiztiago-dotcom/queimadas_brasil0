import numpy as np
from scipy.special import gammaln

def log_fatorial(n):
    """Aproximação ln(n!) usando gammaln."""
    return gammaln(n + 1)

def log_determinante(M):
    """Calcula log do determinante de forma segura."""
    # Uso de slogdet para evitar overflow/underflow
    sign, logdet = np.linalg.slogdet(M)
    if sign <= 0:
        return -np.inf 
    return logdet

def inversa_segura(M):
    """Inversa de matriz com tratamento de erros."""
    try:
        return np.linalg.inv(M)
    except np.linalg.LinAlgError:
        # Tentar pseudo-inversa em caso de singularidade (comum em ICAR sem constraint)
        return np.linalg.pinv(M)
