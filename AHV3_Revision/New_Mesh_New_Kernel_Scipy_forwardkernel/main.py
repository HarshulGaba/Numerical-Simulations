import numpy as np
import math
import os
import scipy
import multiprocessing

# folders = ['/300','/600','/1200','/2400','/4800']
folders=['/1200']
for mesh_size in folders:
    dirName=os.getcwd()+mesh_size
    with open(os.getcwd()+'/flows.py') as file:
        exec(file.read())
    with open(dirName+'/parameters.py') as file:
        exec(file.read())
    with open(os.getcwd()+'/meshgen.py') as file:
        exec(file.read()) 
    # Convolution product
    def ConvProd(m):
        return scipy.ndimage.filters.convolve(m[0],m[1],mode='wrap')

    def utxSave(dirName,i,t,u1,u2):
        np.savez(dirName + '/s' + str("%05d" %i), t=t, u1=u1,u2=u2)
        return

    # Prepares for the loop
    t = 0.
    i = 0
    cfl = .5  ## used only in printAndLog


    u1 = u10(xint)

    u2 = u20(xint)

    #Makes the code faster
    pool1 = multiprocessing.Pool(processes=3)

    # Prepares the omega_eta and eta2 matrix
    # Grid for convolution function for u
    x_eta = np.arange(-eta-delta, eta+delta, delta) ## must be wider than [-eta,eta]
    print(eta)
    Meta = omega_eta(x_eta,eta)
    inteta = np.sum(np.sum(Meta))  #########################
    if inteta!=0:
        Meta  = (1./inteta) * Meta  ## normalization delta**2 missing due to convolution
    # Grid for convolution function for u2
    #x_eta = numpy.arange(-r2_eta-delta, r2_eta+delta, delta) ## must be wider than [-r2_eta,r2_eta]
    del(x_eta,inteta)

    F1 = np.zeros(len(x))#size of cell interface
    F2 = np.zeros(len(x))
    R1 = np.zeros(len(u1))#size of solution
    S1 = np.zeros(len(u1))
    R2 = np.zeros(len(u1))
    Ahalf = F1
    Bhalf =F1
    A=np.zeros(len(u1))
    B=np.zeros(len(u1))
    lamda=.9

    AB = pool1.map_async(ConvProd,[(u1,Meta),(u2,Meta)])
    while t < T:
        while t < ttp[i]:#records the solution file
            A,B= AB.get()

            lamda= 1./(1+12.*max(np.amax(abs(A)),np.amax(abs(B))))
            dt=lamda*delta
            print(lamda)

            
            #Fluxes from all but first
            F1[1:len(u1)] = F_LF1(u1[0:len(u1)-1], u1[1:len(u1)],  .5*(A[0:len(u1)-1]+A[1:len(u1)]),lamda, alpha)
            F2[1:len(u1)] = F_LF2(u2[0:len(u1)-1], u2[1:len(u1)], .5*(B[0:len(u1)-1]+B[1:len(u1)]),lamda, alpha)
            #Source in interior cells
            S1[1:len(u1)-1] = S(u1[1:len(u1)-1], u2[1:len(u1)-1], A[1:len(u1)-1], B[1:len(u1)-1])
            R1 = -S1
            R2 = S1
            #Solution update in Interior cell
            u1[1:len(u1)-1] = u1[1:len(u1)-1] -lamda* (F1[2:len(u1)] - F1[1:len(u1)-1]) + dt * R1[1:len(u1)-1]
            u2[1:len(u1)-1] = u2[1:len(u1)-1] -lamda* (F2[2:len(u1)] - F2[1:len(u1)-1]) + dt * R2[1:len(u1)-1]

            u1[0]=u1[1]
            u2[0]=u2[1]
            u1[-1]=u1[-2]
            u2[-1]=u2[-2]
            
            
            AB = pool1.map_async(ConvProd,[(u1,Meta),(u2,Meta)])
        
            #Check if solution is negative
            if np.amin(u1)<0:
                print('Negative')

        
            if np.amin(u2)<0:
                print('Negative')
        
            t = t + dt
        



        #Saves file
        pp = multiprocessing.Process(target=utxSave,args=(dirName,i,t,u1,u2))
        pp.start()
    
        i = i+1

    pp.join()
