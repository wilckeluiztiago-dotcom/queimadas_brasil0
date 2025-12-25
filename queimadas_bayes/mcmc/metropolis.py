import numpy as np

class Metropolis:
    def __init__(self, modelo, scale_proposta=0.1):
        self.modelo = modelo
        self.scale = scale_proposta
        self.aceites = 0
        self.total = 0

    def step(self, estado_atual, param_key, is_vector=False, index=None):
        """
        Executa um passo de Metropolis para um parâmetro específico.
        """
        self.total += 1
        
        # Proposta
        valor_atual = estado_atual[param_key]
        if is_vector and index is not None:
            valor_atual = valor_atual[index]
        
        proposta_val = valor_atual + np.random.normal(0, self.scale)
        
        # Criar estado proposto (cópia rasa + modificação)
        estado_propost = estado_atual.copy()
        if is_vector:
            # Copiar vetor para não alterar in-place o original antes da decisão
            novo_vetor = estado_atual[param_key].copy()
            novo_vetor[index] = proposta_val
            estado_propost[param_key] = novo_vetor
        else:
            estado_propost[param_key] = proposta_val
            
        # Calcular razao de aceitacao
        # Melhoria: Calcular delta posterior apenas dos termos afetados seria mais rápido,
        # mas calcular tudo é mais seguro e genérico.
        log_p_atual = self.modelo.log_posterior(estado_atual)
        log_p_prop = self.modelo.log_posterior(estado_propost)
        
        if np.log(np.random.rand()) < (log_p_prop - log_p_atual):
            self.aceites += 1
            return estado_propost
        else:
            return estado_atual
            
class MetropolisPositive:
    """Para parâmetros positivos como precisão (tau), proposta no log-space."""
    def __init__(self, modelo, scale_proposta=0.1):
        self.modelo = modelo
        self.scale = scale_proposta
        self.aceites = 0
        self.total = 0

    def step(self, estado_atual, param_key):
        self.total += 1
        valor_atual = estado_atual[param_key]
        
        # Proposta no log-space: log_prop ~ Normal(log(atual), scale)
        # prop = atual * exp(noise)
        noise = np.random.normal(0, self.scale)
        proposta_val = valor_atual * np.exp(noise)
        
        estado_propost = estado_atual.copy()
        estado_propost[param_key] = proposta_val
        
        log_p_atual = self.modelo.log_posterior(estado_atual)
        log_p_prop = self.modelo.log_posterior(estado_propost)
        
        # Correção Jacobiana log-normal: + log(prop) - log(atual) = noise
        # log_ratio = log_p_prop - log_p_atual + noise 
        if np.log(np.random.rand()) < (log_p_prop - log_p_atual + noise):
            self.aceites += 1
            return estado_propost
        else:
            return estado_atual
