import numpy as np
from scipy.optimize import least_squares

def decay_fit(t,y,x0):
    return least_squares(lambda p:x0*np.exp(-p[0]*t)-y,[.1],bounds=(0,np.inf)).x[0]
