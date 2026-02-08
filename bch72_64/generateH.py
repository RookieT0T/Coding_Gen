import numpy as np
np.set_printoptions(linewidth=600)

def generatePCMatrix(generatorMatrix, n, k):
    parityColumn = generatorMatrix[:, k:n]
    parityColumnT = parityColumn.T  # find the transpose of columns for parity check bits in G
    identity_matrixH = np.identity(n - k, dtype=int)

    pcMatrix = np.hstack((parityColumnT, identity_matrixH)) # H = [P_t | I] or H = [I | P_t]; both forms work
    return pcMatrix