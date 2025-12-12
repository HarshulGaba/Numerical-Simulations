import numpy as np
from scipy.integrate import quad
#import scipy.signal
import sys
import glob
import os
import time
import multiprocessing

# folders = ['/300','/600','/1200','/2400','/4800']

folders = ['/4800','/9600']
for mesh_size in folders:
    dirName=os.getcwd()+mesh_size
    with open(os.getcwd()+'/flows.py') as file:
        exec(file.read())
    with open(dirName+'/parameters.py') as file:
        exec(file.read())
    with open(os.getcwd()+'/meshgen.py') as file:
        exec(file.read()) 
        
    #Importing the files for livraries


    ## To print and record in the log file
    def printAndLog(dirName,line):
        print(line)
        logFile = open(dirName+'/logFile.txt','a+')
        logFile.writelines(line+'\n')
        logFile.close()
        return


    # To save to disk
    def utxSave(dirName,i,t,u1,u2):
        np.savez(dirName + '/s' + str("%05d" %i), t=t, u1=u1,u2=u2)
        return


    # Initializes the logfile
    logFile = open(dirName + '/logFile.txt','w+')
    logFile.close()
    timeStart = time.time()



    # Prepares for the loop
    t = 0.
    i = 0
    cfl = .5  ## used only in printAndLog


    u1 = u10(xint)

    u2 = u20(xint)

    #Makes the code faster
    pool1 = multiprocessing.Pool(processes=12)



    F1 = np.zeros(len(x))#size of cell interface
    F2 = np.zeros(len(x))
    R1 = np.zeros(len(u1))#size of solution
    S1 = np.zeros(len(u1))
    R2 = np.zeros(len(u1))
    Ahalf = F1
    Bhalf =F1
    A=np.zeros(len(u1))
    B=np.zeros(len(u1))
    lamda=.5
    Full =quad(omega_eta, 0, eta,args=(eta))[0]
    print(Full)

    AhalfBhalf= pool1.map_async(Ain,[[u1,delta,xint,x],[u2,delta,xint,x]])

    while t < T:
        while t < ttp[i]:#records the solution file
            print(t)
            Ahalf,Bhalf= AhalfBhalf.get()

            Ahalf=Ahalf/Full
            Bhalf=Bhalf/Full
            A=(Ahalf[0:len(u1)]+Ahalf[1:len(x)])*.5
            B=(Bhalf[0:len(u1)]+Bhalf[1:len(x)])*.5

            lamda= 1./(1+12.*(1+max(np.amax(abs(Ahalf)),np.amax(abs(Bhalf)))))
            dt=lamda*delta

            
            #Fluxes from all but first
            F1[1:len(u1)] = F_LF1(u1[0:len(u1)-1], u1[1:len(u1)],  Ahalf[1:len(u1)],lamda, alpha)
            F2[1:len(u1)] = F_LF2(u2[0:len(u1)-1], u2[1:len(u1)], Bhalf[1:len(u1)],lamda, alpha)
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
            u2[-1]=u2[-2] ## Gave good rates with u2[1]
            
            
            AhalfBhalf= pool1.map_async(Ain,[[u1,delta,xint,x],[u2,delta,xint,x]])
        
            #Check if solution is negatove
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
    timeEnd = time.time() - timeStart
    printAndLog(dirName,'time    =  '+ str(timeEnd))
    printAndLog(dirName,time.ctime())