import numpy as np

def integrate(f, t, x0, method='rk4'):
    t = np.asarray(t, dtype=float)
    if len(t)<2 or np.any(np.diff(t)<=0):
        raise ValueError('Time grid must increase')
    if method not in ('euler','rk4'):
        raise ValueError('Unknown method')
    x = np.empty((len(t), np.size(x0)))
    x[0] = x0
    for i,h in enumerate(np.diff(t)):
        a, y = t[i], x[i]
        k1 = np.asarray(f(a,y))
        if method == 'euler':
            x[i+1] = y+h*k1
        else:
            k2 = np.asarray(f(a+h/2,y+h*k1/2))
            k3 = np.asarray(f(a+h/2,y+h*k2/2))
            k4 = np.asarray(f(a+h,y+h*k3))
            x[i+1] = y+h*(k1+2*k2+2*k3+k4)/6
    return x
