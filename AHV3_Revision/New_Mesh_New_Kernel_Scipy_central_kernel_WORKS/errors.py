import numpy as np
import math
import os
import matplotlib.pyplot as plt

# folders = ['/300','/600','/1200','/2400','/4800','/9600']
folders = ['/300','/600','/1200','/2400','/4800']
errors=[]
for i in range(len(folders)-1):
    # Load the NPZ file
    small = np.load(os.getcwd()+folders[i]+'/s00003.npz')
    large = np.load(os.getcwd()+folders[i+1]+'/s00003.npz')

    # read the arrays
    u1s = small['u1']
    u1l = large["u1"]
    u2s = small['u2']
    u2l = large['u2']

    def CreateNewArray(arr):
        newArr = np.zeros(arr.shape[0]*2)
        for i in range(newArr.shape[0]):
            newArr[i] = arr[math.floor(i/2)]

        return newArr

    def CalculateError(arr_1, arr_2):
        """
        Calculated the error between two arrays:
        arr_1: array of dimension NxN
        arr_2: array of dimension 2Nx2N
        computes Sum|A_[i,j]-A[i,j]|"""

        extendedArray = CreateNewArray(arr_1)
        errorMatrix = np.absolute(extendedArray-arr_2)
        return np.sum(errorMatrix)
   
    err1 = CalculateError(u1s, u1l)
    err2 = CalculateError(u2s, u2l)
    errors.append((err1+err2)*((0.05/2**(i+1))**2))

print(errors)