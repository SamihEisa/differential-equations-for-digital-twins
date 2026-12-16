import numpy as np

def kalman(y,a=.95,q=.01,r=.1,x0=0.,p0=1.,gate=np.inf):
    x,p=x0,p0; estimates=[]; variances=[]; accepted=[]
    for z in y:
        x,p=a*x,a*a*p+q
        ok=np.isfinite(z) and (z-x)**2/(p+r)<=gate
        if ok:
            k=p/(p+r); x+=k*(z-x); p=(1-k)**2*p+k*k*r
        estimates.append(x); variances.append(p); accepted.append(ok)
    return np.array(estimates),np.array(variances),np.array(accepted)
