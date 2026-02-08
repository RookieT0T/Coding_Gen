import numpy as np

np.set_printoptions(linewidth=200)

def generatePCMatrix(generatorMatrix, n, k):
    parityColumn = generatorMatrix[:, 0:n-k]
    parityColumnT = parityColumn.T  # find the transpose of columns for parity check bits in G
    #print(parityColumnT)
    identity_matrixH = np.identity(n - k, dtype=int)

    pcMatrix = np.hstack((identity_matrixH, parityColumnT)) # H = [P_t | I] or H = [I | P_t]; both forms work
    return pcMatrix