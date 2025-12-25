import logging
import sys
from .config import LOG_DIR

def configurar_logger(nome='queimadas_bayes'):
    """Configura o logger para o projeto."""
    logger = logging.getLogger(nome)
    logger.setLevel(logging.DEBUG)

    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(module)s - %(message)s'
    )

    # Handler para arquivo
    file_handler = logging.FileHandler(LOG_DIR / 'execucao.log')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    # Handler para console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # Adicionar handlers se não existirem
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger

logger = configurar_logger()
