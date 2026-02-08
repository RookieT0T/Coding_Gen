import galois
import numpy as np
import generateH as H

def printArray(array):
    for i in array:
        print(i)

def concatenate(parityCheckMatrix, k):
    identity_matrix = np.identity(k, dtype=int)
    generatorMatrix = np.hstack((parityCheckMatrix, identity_matrix))
    return generatorMatrix

def generateGeneratorMatrix():
    GF2 = galois.GF(2)
    n = 72   # codeword length
    k = 64   # dataword length
    
    # multi valid generator polynomials acquired from matlab & monic polynomial g(x) of degree n−k
    # [1, 0, 1, 1, 0, 1, 1, 0, 1] -> 1 + x^2 + x^3 + x^5 + x^6 + x^8
    generatorPoly = [[1, 0, 0, 0, 0, 0, 0, 0, 1],
                #    [1, 0, 0, 0, 1, 0, 0, 0, 1],   # polynomials commented out don't have inverse matrix
                #    [1, 0, 1, 0, 0, 0, 1, 0, 1],
                #    [1, 0, 1, 1, 0, 1, 1, 0, 1],
                #    [1, 1, 0, 1, 0, 1, 0, 1, 1],
                #    [1, 1, 1, 0, 0, 0, 1, 1, 1],
                #    [1, 1, 1, 1, 1, 1, 1, 1, 1]
                ]
        
    Gs = []     # hold G of each valid generator polynomial
    
    for poly in generatorPoly:
        galoisPoly = galois.Poly(poly[::-1], field=GF2)    # acquired from matlab & monic polynomial g(x) of degree n−k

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
            # print(fullCoefficients)

            parityCheckMatrix.append(fullCoefficients[::-1])
        
        parityCheckMatrix = np.array(parityCheckMatrix)
        G = concatenate(parityCheckMatrix, k)
        # print(np.array2string(G, threshold=np.inf))
        Gs.append(G)
    
    return Gs