import numpy as np
from src.solvers.core import integrate
from src.models.core import gait
from src.estimation.core import decay_fit
from src.identification.core import sparse_fit
from src.assimilation.core import kalman
from src.validation.core import rmse

def test_rk4():
    t=np.linspace(0,2,101); assert abs(integrate(lambda t,x:-x,t,[1])[-1,0]-np.exp(-2))<1e-8

def test_euler():
    assert integrate(lambda t,x:-.5*x,[0,1,2],[10],'euler')[-1,0]==2.5

def test_gait_bounds():
    x=integrate(gait,np.linspace(0,45,4501),[1.3,0,.1]); assert np.all((x[:,1]>=0)&(x[:,1]<=1)); assert np.allclose(x[:,2],.1)

def test_fit():
    t=np.arange(6.); assert abs(decay_fit(t,10*np.exp(-.4*t),10)-.4)<1e-6

def test_sparse():
    x=np.linspace(1,10,100); assert np.allclose(sparse_fit(x,-.5*x),[0,-.5,0])

def test_gate():
    x,p,ok=kalman([1,np.nan,100],a=1,x0=1,gate=9); assert ok.tolist()==[True,False,False]; assert np.all(p>=0)

def test_rmse():
    assert rmse([0,2],[0,0])==np.sqrt(2)
