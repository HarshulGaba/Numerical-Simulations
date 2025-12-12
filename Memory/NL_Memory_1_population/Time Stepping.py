import time
import numpy as np
import math
from scipy.integrate import quad
import os
import matplotlib.pyplot as plt
import multiprocessing


folders = ['/300','/600','/1200','/2400']
for mesh_size in folders:
    dirName=os.getcwd()+mesh_size
    with open(os.getcwd()+'/flows.py') as file:
        exec(file.read())
    with open(dirName+'/parameters.py') as file:
        exec(file.read())
    with open(os.getcwd()+'/meshgen.py') as file:
        exec(file.read()) 
    print(x_l)
    def utxSave(dirName, i, t, u1):
        np.savez(dirName + '/s' + str("%05d" % i), t=t, u1=u1)
        return


    def compute_c_chunk_args(chunk_start, chunk_end, U, xint, ty, omega_eta, Gamma_eta, Full):
        start_index, end_index = chunk_start, chunk_end
        c_chunk = np.zeros((it + 1, end_index - start_index))
        for j in range(it + 1):
            for i in range(start_index, end_index):
                c_chunk[j, i - start_index] = h * np.sum(
                    omega_eta(xint[:M] - x[i]) * Gamma_eta(t - ty[j]) * U[j, :M]
                ) / Full[0]
        return c_chunk

    while t <= T:
        while t <= ttp[ip]:
            num_processes = 12  # Set the desired number of processes
            base_chunk_size = M // num_processes  # Integer division for base chunk size
            remaining_elements = M % num_processes  # Extra elements to distribute

            chunk_sizes = [base_chunk_size for _ in range(num_processes)]  # Create a list of base chunk sizes
            for i in range(remaining_elements):  # Distribute extra elements evenly
                chunk_sizes[i] += 1

            args_list = []
            start_index = 0
            for chunk_size in chunk_sizes:
                end_index = start_index + chunk_size
                args_list.append((start_index, end_index, U, xint, ty, omega_eta, Gamma_eta, Full))
                start_index = end_index

            with multiprocessing.Pool(processes=num_processes) as pool:
                c_chunks = pool.starmap(compute_c_chunk_args, args_list)

            c = np.concatenate(c_chunks, axis=1)

            V = C.copy()

            for i in range(M):
                C[i] = dt*np.sum(c[:, i])/Full_t[0]
                V[i] = v(C[i])

            F[1:M] = F_lf(V[1:M], xint[:-1], xint[1:], u[:-1], u[1:], lamda)
            u[1:M-1] = u[1:M-1] - lamda*(F[2:M]-F[1:M-1])
            u[0] = u[1]
            u[M-1] = u[M-2]

            U = np.concatenate((U.copy(), u.reshape(1, -1)))
            it = it+1
            t = t+dt
            print(t)

        utxSave(dirName, ip, t, u)

        ip = ip+1

