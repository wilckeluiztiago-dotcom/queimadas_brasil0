from abc import ABC, abstractmethod

class ModeloBayesiano(ABC):
    @abstractmethod
    def log_posterior(self, estado):
        """Calcula o log-posterior total dado um estado."""
        pass
    
    @abstractmethod
    def inicializar_estado(self):
        """Retorna um estado inicial válido."""
        pass
