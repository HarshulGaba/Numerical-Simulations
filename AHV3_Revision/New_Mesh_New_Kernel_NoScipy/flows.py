def g1(u):
    return 1-u

def g2(u):
    return 1-u

def v1(u):
    return 1.5*(1-u)

def v2(u):
    return 2.5*(1-u)

def f1(u):
    return g1(u)*u

def f2(u):
    return g2(u)*u

def plus(a):
    return 0.5*(abs(a)+a)

def minus(a):
    return 0.5*(abs(a)-a)

def S(a, b, A, B):
    return plus(g2(b)*v2(B)-g1(a)*v1(A))*a - minus(g2(b)*v2(B)-g1(a)*v1(A))*b

def F_LF1(a, b, c1half,L, alpha):
    return v1(c1half)*(f1(a)+f1(b))/2 - (alpha/(2*L))*(b-a)

def F_LF2(a, b, c2half,L, alpha):
    return v2(c2half)*(f2(a)+f2(b))/2 - (alpha/(2*L))*(b-a)
def Ain(args):
    u, h, y, x=args[0] , args[1] , args[2],args[3]
    return h*sum([omega_eta(yi-x,eta)*ui for yi,ui in zip(y,u)])
def sqya(args):
    u, h, y, x=args[0] , args[1] , args[2],args[3]
    return h*sum([x*yi*ui for yi,ui in zip(y,u)])