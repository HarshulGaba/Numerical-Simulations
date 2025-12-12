import time
import numpy as np
import math
from scipy.integrate import quad
import os
import multiprocessing

start_time = time.time()

# Define the functions
def f(u): return u
def f_prime(x, u): return 1
def v(x): return (1-x)*(x < 1)
eta_x = 20*3/480
eta_t = 20*3/480*0.1
def omega_eta(x): return ((-x * (eta_x + x))**3) * ((-eta_x <= x) & (x <= 0))
def Gamma_eta(x): return ((x * (eta_t - x))**3) * ((0 <= x) & (x <= eta_t))
alpha = 1/3

# Initial Data for two populations
def u_o1(x): return 0.25*(-0.9 <= x)*(x <= 0.1) + 0.5*(0.1 < x)*(x <= 0.3)
def u_o2(x): return 0.5*(-0.8 <= x)*(x <= 0.2) + 0.3*(0.2 < x)*(x <= 0.4)

# Flux functions for population 1
def F_god1(x, y, u, v): return u
def F_lf1(c, x, y, u, v, L): return c*(u+v)*0.5 - 0.5*alpha/(L)*(v-u)

# Flux functions for population 2
def F_god2(x, y, u, v): return u  # Define according to the specifics of u2
def F_lf2(c, x, y, u, v, L): return c*(u+v)*0.5 - 0.5*alpha/(L)*(v-u)  # Define according to the specifics of u2

# Initial conditions and grid setup
x_l = -1.5
x_r = 1.5
M = 960
h = (x_r-x_l)/M
lamda = 0.1
dt = lamda*h
T = 0.5
CFL = .9
Full = quad(omega_eta, -eta_x, 0)
Full_t = quad(Gamma_eta, 0, eta_t)

dirName = os.getcwd()

t = 0
ty = np.arange(0, T+dt, dt)
x = np.arange(x_l, h+x_r, h)
xint = np.arange(x_l+h/2, x_r, h)

F1 = np.zeros(M+1)
F2 = np.zeros(M+1)
C = np.zeros(M+1)

uint1 = u_o1(xint)
u1 = u_o1(xint)
U1 = np.zeros((1, M))

uint2 = u_o2(xint)
u2 = u_o2(xint)
U2 = np.zeros((1, M))

c1 = np.zeros(M+1)
c2 = np.zeros(M+1)

it = 0
ttp = np.linspace(0, T, 4)
ip = 0

# Function to save results
def utxSave(dirName, i, t, u1, u2):
    np.savez(dirName + '/s' + str("%05d" % i), t=t, u1=u1, u2=u2)
    return

# Function to compute c_chunk for a single population
def compute_c_chunk_args(chunk_start, chunk_end, U, xint, ty, omega_eta, Gamma_eta, Full):
    start_index, end_index = chunk_start, chunk_end
    c_chunk = np.zeros((it + 1, end_index - start_index))
    for j in range(it + 1):
        for i in range(start_index, end_index):
            c_chunk[j, i - start_index] = h * np.sum(
                omega_eta(xint[:M] - x[i]) * Gamma_eta(t - ty[j]) * U[j, :M]
            ) / Full[0]
    return c_chunk

# Time-stepping loop for two populations
print(start_time)
while t <= T:
    while t <= ttp[ip]:
        num_processes = 12
        base_chunk_size = M // num_processes
        remaining_elements = M % num_processes

        chunk_sizes = [base_chunk_size for _ in range(num_processes)]
        for i in range(remaining_elements):
            chunk_sizes[i] += 1

        args_list1 = []
        args_list2 = []
        start_index = 0
        for chunk_size in chunk_sizes:
            end_index = start_index + chunk_size
            args_list1.append((start_index, end_index, U1, xint, ty, omega_eta, Gamma_eta, Full))
            args_list2.append((start_index, end_index, U2, xint, ty, omega_eta, Gamma_eta, Full))
            start_index = end_index

        with multiprocessing.Pool(processes=num_processes) as pool:
            c_chunks1 = pool.starmap(compute_c_chunk_args, args_list1)
            c_chunks2 = pool.starmap(compute_c_chunk_args, args_list2)

        c1 = np.concatenate(c_chunks1, axis=1)
        c2 = np.concatenate(c_chunks2, axis=1)

        V1 = C.copy()
        V2 = C.copy()

        for i in range(M):
            C[i] = dt*np.sum(c1[:, i])/Full_t[0]
            V1[i] = v(C[i])
            C[i] = dt*np.sum(c2[:, i])/Full_t[0]
            V2[i] = v(C[i])

        F1[1:M] = F_lf1(V1[1:M], xint[:-1], xint[1:], u1[:-1], u1[1:], lamda)
        F2[1:M] = F_lf2(V2[1:M], xint[:-1], xint[1:], u2[:-1], u2[1:], lamda)
        u1[1:M-1] = u1[1:M-1] - lamda*(F1[2:M]-F1[1:M-1])
        u2[1:M-1] = u2[1:M-1] - lamda*(F2[2:M]-F2[1:M-1])
        u1[0] = u1[1]
        u1[M-1] = u1[M-2]
        u2[0] = u2[1]
        u2[M-1] = u2[M-2]

        U1 = np.concatenate((U1.copy(), u1.reshape(1, -1)))
        U2 = np.concatenate((U2.copy(), u2.reshape(1, -1)))
        it = it + 1
        t = t + dt
        print(t)

    utxSave(dirName, ip, t, u1, u2)

    ip = ip + 1
