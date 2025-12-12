x_l = 0
x_r = 4
M = 480*8  # Total number of cells
h = (x_r-x_l)/M  # Mesh size
lamda = 0.1
dt = lamda*h

T = 0.5  # Final Time
CFL = .9

# # Full=integral(omega_eta,-eta_x,0)
Full = quad(omega_eta, -eta_x, 0)

# # Full_t=integral(Gamma_eta,0,eta_t)
Full_t = quad(Gamma_eta, 0, eta_t)
