xl= -4
xr =4

import numpy as np
import math
delta = .00625/2
T = .5
ttp = np.linspace(0,T,4)
alpha =1./3
eta=.0625
def u10(x):
    return (np.sin(np.pi*x/2))**2*(-2<=x)*(x<=2)

def u20(x):
    return (np.cos(np.pi*x/4))**2*(-2<=x)*(x<=2)


def omega_eta(x,eta): # to be normalized
    return 2*(((eta+x)/(eta**2)))*((x>=-eta)*(x<=0))
