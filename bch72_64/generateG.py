import galois
import numpy as np

np.set_printoptions(linewidth=600)

def concatenate(parityCheckMatrix, k):
    identity_matrix = np.identity(k, dtype=int)
    # G = [I | P], different from G in cyclic coding for simplifying shortening process 
    generatorMatrix = np.hstack((identity_matrix, parityCheckMatrix))
    return generatorMatrix

def shorten(G, k, n):
    G_colShortened = G[: , G.shape[1] - n:G.shape[1]]
    G_rowShortened = G_colShortened[G.shape[0] - k:G.shape[0], :]
    #print(G_rowShortened.shape)
    return G_rowShortened

def generateGeneratorMatrix(targetK = 64, targetN = 72):
    GF2 = galois.GF(2)

    # BCH(255, 247, t == 1) because BCH is a subclass of cyclic code with certain error correction capability
    # it should share the similar coding structure
    n = 255   # codeword length
    k = 247   # dataword length

    # generator polynomial acquired from matlab & monic polynomial g(x) of degree n−k
    # [1, 0, 0, 0, 1, 1, 1, 0, 1] -> x^8 + x^4 + x^3 + x^2 + 1
    generatorPoly = [[1, 0, 0, 0, 1, 1, 1, 0, 1]]
        
    Gs = []     # hold G of each valid generator polynomial
    for poly in generatorPoly:
        galoisPoly = galois.Poly(poly, field=GF2)    # acquired from matlab & monic polynomial g(x) of degree n−k

        parityCheckMatrix = []

        # because dataword is k bit, generator matrix has k rows
        for i in range(k):
            coefficents = [0] * n   # n - k + 1 + k - 1 == n
            index = (n - k) + i
            coefficents[index] = 1
            coefficentsReversed = coefficents[::-1] # reverse coefficients to match descending order of powers (highest degree first)
            # print(coefficentsReversed)
    
            dividend = galois.Poly(coefficentsReversed, field=GF2)
            quotient, remainder = divmod(dividend, galoisPoly)

            # because generator polynomial has the degree at most n - k, the remainder has the degree at most n - k - 1
            temp = remainder.coeffs.tolist()
            fullLength = n - k
            fullCoefficients = ([0] * (fullLength - len(temp))) + temp

            parityCheckMatrix.append(fullCoefficients[::-1])
        
        parityCheckMatrix = np.array(parityCheckMatrix)
        G = concatenate(parityCheckMatrix, k)
        # print(np.array2string(G, threshold=np.inf))
        
        # shorten BCH(255, 247) for reducing storage overhead and making fair comparisons
        G_shortened = shorten(G, targetK, targetN)
        # print(np.array2string(G_shortened, threshold=np.inf))
        Gs.append(G_shortened)    

    return Gs