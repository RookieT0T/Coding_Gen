import random

def printArray(array):
    for i in array:
        print(i)

def generatePCEs():
    # generate the parity check equation for each parity check bit
    # each parity check bit is calculated using the even parity over a set of 8 dataword bits
    parityCheckEquations = []

    for i in range(8):
        temp = [i for i in range(i * 8, (i + 1) * 8)]
        parityCheckEquations.append(temp)
        
    return parityCheckEquations