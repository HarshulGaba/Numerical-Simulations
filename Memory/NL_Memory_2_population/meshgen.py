t = 0

# ty=0:dt:T
ty = np.arange(0, T+dt, dt)

# x=x_l:h:x_r; % #x=M+1 Cell boundary
x = np.arange(x_l, h+x_r, h)

# xint=x_l+h/2:h:x_r-h/2; % #xint=M Cell center
xint = np.arange(x_l+h/2, x_r, h)

# F=zeros(1,M+1); %F(i)=F_{i-1/2}
F = np.zeros(M+1)

# C=zeros(M+1,1)
C = np.zeros(M+1)

uint = (u_o(xint))
u = (u_o(xint))
U = np.zeros((1, M))
c = np.zeros(M+1)

it = 0
ttp = np.linspace(0, T, 4)
ip = 0