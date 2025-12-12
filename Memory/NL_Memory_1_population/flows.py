# f= @(u) u; % Flux
def f(u): return u


# f_prime=@(x,u) 1;  %Derivative of the flux
def f_prime(x, u): return 1


# v=@(x) (1-x).*(x<1);
def v(x): return (1-x)*(x < 1)


eta_x = 20*3/480
eta_t = 20*3/480*0.1


def omega_eta(x): 
    return ((-x * (eta_x + x))**3) * ((-eta_x <= x) & (x <= 0))


def Gamma_eta(x): 
    return ((x * (eta_t - x))**3) * ((0 <= x) & (x <= eta_t))


alpha = 1/3

# u_o= @(x) 0.25*(-0.9<=x).*(x<=.1)+0.5*(0.1<=x).*(x<=0.3); %Initial Data


def u_o(x): return 0.25*(-0.9 <= x)*(x <= 0.1) + 0.5*(0.1 < x)*(x <= 0.3)


# F_god = @ (x,y,u,v) u;% Numerical Flux
def F_god(x, y, u, v): return u


# F_LF = @ (c,x,y,u,v,L) c.*(u+v)/2 -(alpha/(2*L))*(v-u)
def F_lf(c, x, y, u, v, L): return c*(u+v)*0.5 - 0.5*alpha/(L)*(v-u)