import numpy as np
from .modelo_base import ModeloBayesiano
from ..estatistica.distribuicoes import Normal, PoissonDist, GammaDist, ICAR
from ..estatistica.priors import Priors
from ..dados.geografia import obter_matriz_adjacencia

class ModeloBYM(ModeloBayesiano):
    def __init__(self, y, E, W_pysal, X=None):
        """
        y: observed counts (vector)
        E: expected counts / offset (vector)
        W_pysal: libpysal weights object
        X: Covariates matrix (opcional)
        """
        self.y = np.array(y)
        self.E = np.array(E)
        self.W = obter_matriz_adjacencia(W_pysal)
        self.n = len(y)
        self.X = X # Implementação futura de regressão completa
        
    def log_likelihood(self, estado):
        """
        log(theta) = alpha + u + v
        theta = exp(alpha + u + v)
        Y ~ Poisson(E * theta)
        """
        alpha = estado['alpha']
        u = estado['u']
        v = estado['v']
        
        # Log-rate
        log_theta = alpha + u + v
        mu = self.E * np.exp(log_theta)
        
        return PoissonDist.logpdf(self.y, mu)
    
    def log_priors(self, estado):
        lp = 0
        
        # Priors Hiperparâmetros (precisões)
        tau_u = estado['tau_u']
        tau_v = estado['tau_v']
        
        lp += GammaDist.logpdf(tau_u, Priors.TAU_U_ALPHA, Priors.TAU_U_BETA)
        lp += GammaDist.logpdf(tau_v, Priors.TAU_V_ALPHA, Priors.TAU_V_BETA)
        
        # Prior Alpha
        lp += Normal.logpdf(estado['alpha'], Priors.ALPHA_MU, Priors.ALPHA_SIGMA)
        
        # Prior Latent Variables
        # v ~ Normal(0, 1/sqrt(tau_v))  -> scale = 1/sqrt(tau)
        lp += Normal.logpdf(estado['v'], 0, 1.0/np.sqrt(tau_v))
        
        # u ~ ICAR(W, tau_u)
        lp += ICAR.logpdf(estado['u'], self.W, tau_u)
        
        # Constraint sum(u) = 0 logicamente é imposta no sampler ou ignorada se soft
        # Aqui calculamos a densidade pura.
        
        return lp

    def log_posterior(self, estado):
        ll = self.log_likelihood(estado)
        lp = self.log_priors(estado)
        return ll + lp

    def inicializar_estado(self):
        return {
            'alpha': 0.0,
            'u': np.zeros(self.n),
            'v': np.zeros(self.n),
            'tau_u': 1.0,
            'tau_v': 1.0
        }
