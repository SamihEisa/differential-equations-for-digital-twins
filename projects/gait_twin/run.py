import numpy as np
from src.models.core import gait
from src.solvers.core import integrate
from src.assimilation.core import kalman
from src.validation.core import rmse

def main():
    # Scalar speed tracking baseline, not a latent fatigue estimator.
    t=np.linspace(0,45,451); truth=integrate(gait,t,[1.3,0,.1])[:,0]
    rng=np.random.default_rng(42); y=truth+rng.normal(0,.05,len(t)); y[100]+=2; y[200:210]=np.nan
    for gate in [np.inf,9]:
        x,p,ok=kalman(y,a=1,q=.02,r=.0025,x0=1.3,gate=gate)
        print(f'gate={gate}: RMSE={rmse(x,truth):.4f}, rejected/missing={sum(~ok)}')
if __name__=='__main__': main()
