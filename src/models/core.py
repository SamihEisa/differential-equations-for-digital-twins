import numpy as np

def cooling(t,x,k=.1,ambient=20):
    return -k*(x-ambient)

def oscillator(t,x,m=1,c=.5,k=4):
    return np.array([x[1],(-c*x[1]-k*x[0])/m])

def activity(t):
    return float(t%30 < 15)

def gait(t,x,alpha=.12,beta=.08,gamma=1.5,v0=1.3,slow_rate=0):
    # Synthetic teaching model; time in minutes, speed in m/s.
    v,f,s=x; u=activity(t)
    return np.array([gamma*(u*v0*(1-s)*(1-f)-v),alpha*u*(1-f)-beta*f,slow_rate*(1-s)])
