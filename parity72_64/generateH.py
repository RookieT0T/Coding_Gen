import random
import numpy as np

np.set_printoptions(linewidth=200)

def generatePCMatrix(generatorMatrix):
    parityColumn = generatorMatrix[: , 64:72]
    parityColumnT = parityColumn.T  # find the transpose of columns for parity check bits in G
    #print(parityColumnT)
    identity_matrixH = np.identity(72 - 64, dtype=int)

    pcMatrix = np.hstack((parityColumnT, identity_matrixH)) # H = [P_t | I]
    return pcMatrix