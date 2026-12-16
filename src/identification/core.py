import numpy as np

def sparse_fit(x,dx,threshold=.05,iterations=8):
    A=np.column_stack([np.ones_like(x),x,x*x]); c=np.linalg.lstsq(A,dx,rcond=None)[0]
    for _ in range(iterations):
        active=np.abs(c)>=threshold; c[:]=0
        if active.any(): c[active]=np.linalg.lstsq(A[:,active],dx,rcond=None)[0]
    return c
