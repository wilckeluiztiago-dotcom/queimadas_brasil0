import numpy as np
from tqdm import tqdm
from .metropolis import Metropolis, MetropolisPositive
from ..infra.logger import logger
from ..infra.config import MCMC_ITERACOES, MCMC_BURN_IN, MCMC_THINNING

class AmostradorMCMC:
    def __init__(self, modelo):
        self.modelo = modelo
        self.amostras = []
        
        # Inicializar steppers com escalas tunadas manualmente por heurística
        self.step_alpha = Metropolis(modelo, scale_proposta=0.05)
        self.step_u = Metropolis(modelo, scale_proposta=0.1) 
        self.step_v = Metropolis(modelo, scale_proposta=0.1)
        self.step_tau = MetropolisPositive(modelo, scale_proposta=0.2)
        
    def executar(self, iteracoes=MCMC_ITERACOES):
        estado = self.modelo.inicializar_estado()
        logger.info(f"Iniciando MCMC com {iteracoes} iterações...")
        
        for i in tqdm(range(iteracoes), desc="MCMC Sampling"):
            # Update Alpha
            estado = self.step_alpha.step(estado, 'alpha')
            
            # Update Taus
            estado = self.step_tau.step(estado, 'tau_u')
            estado = self.step_tau.step(estado, 'tau_v')
            
            # Update Latent Fields (Element-wise scan)
            # Isso é lento em Python puro, mas aceitável para 27 estados.
            for idx in range(self.modelo.n):
                estado = self.step_u.step(estado, 'u', is_vector=True, index=idx)
                estado = self.step_v.step(estado, 'v', is_vector=True, index=idx)
            
            # Centralizar u (constraint sum(u)=0) para identificabilidade
            # u_mean = np.mean(estado['u'])
            # estado['u'] -= u_mean
            # estado['alpha'] += u_mean # Jogar média para o intercepto
            
            if i >= MCMC_BURN_IN and i % MCMC_THINNING == 0:
                self.salvar_amostra(estado)
                
        logger.info("Amostragem concluída.")
        self.relatorio_aceite()
        return self.amostras

    def salvar_amostra(self, estado):
        # Deep copy ou dict com valores
        amostra = {
            'alpha': estado['alpha'],
            'tau_u': estado['tau_u'],
            'tau_v': estado['tau_v'],
            'u': estado['u'].copy(),
            'v': estado['v'].copy()
        }
        self.amostras.append(amostra)
        
    def relatorio_aceite(self):
        logger.info(f"Aceite Alpha: {self.step_alpha.aceites/self.step_alpha.total:.2%}")
        logger.info(f"Aceite Tau: {self.step_tau.aceites/self.step_tau.total:.2%}")
