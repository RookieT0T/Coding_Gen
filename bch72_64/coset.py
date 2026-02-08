import numpy as np

def generateZeroCoset(G):
    # generate all 8-bit vectors
    vectors = np.array([list(format(i, '08b')) for i in range(2**8)], dtype=int)
    #print(np.array2string(vectors, threshold=np.inf)) 

    coset = np.dot(vectors, G) % 2
    #print(coset.shape)
    #print(np.array2string(coset, threshold=np.inf)) 
    return coset

def generateAnotherCoset(zeroCoset):
    dummy = zeroCoset
    
    # in this case, dataword is the syndrome mapped to the coset
    dataword = np.random.randint(0, 2, 64, dtype=int)
    
    dataword_padded = np.concatenate((dataword, np.zeros(8, dtype=int)))
    dummy = (dummy + dataword_padded) % 2

    return (dummy, dataword)

def findInverse(matrix):
    n = matrix.shape[0]
    identity = np.eye(n, dtype=int)
    augmented = np.hstack([matrix, identity]) % 2
    
    for col in range(n):
        pivot = np.where(augmented[col:, col] == 1)[0]
        pivot = pivot[0] + col
    
        augmented[[col, pivot]] = augmented[[pivot, col]]
        
        for row in range(n):
            if row != col and augmented[row, col] == 1:
                augmented[row] = (augmented[row] + augmented[col]) % 2
    
    # find the inverse
    return augmented[:, n:] % 2

def generateGSharp(G):
    # for dual codes, ham's generator matrix is its parity check matrix
    At_dot_A = np.dot(G, G.T) % 2
    At_dot_A_inversed = findInverse(At_dot_A)
    At_dot_A_inversed_dot_At = np.dot(At_dot_A_inversed, G) % 2
    return At_dot_A_inversed_dot_At

def countOnes(codeword):
    ans = 0
    for bit in codeword:
        ans += bit
    return ans

def getTransCosetLeader(zeroCoset, codeword1, codeword2):
    # a coset element in the translate coset
    translateCosetElement = (codeword1 + codeword2) % 2

    # populate the translate coset
    translateCoset = zeroCoset
    for row in range(zeroCoset.shape[0]):
        zeroCosetElement = zeroCoset[row , :]
        newEle = (zeroCosetElement + translateCosetElement) % 2
        translateCoset[row] = newEle
        
    #print(translateCoset.shape)
    #print(np.array2string(translateCoset, threshold=np.inf))

    # find the minimum weight element in the translate coset
    ans = translateCoset[0 , :]
    minimum = 73
    for row in range(translateCoset.shape[0]):
        codeword = translateCoset[row , :]
        numOfOnees = countOnes(codeword)
        if numOfOnees < minimum:
            ans = codeword
            minimum = numOfOnees

    return ans

def isAllZero(cosetElement):
    for e in cosetElement:
        if e == 1:
            return False
    return True

def findDistance(coset):
    minDistance = 73
    maxDistance = -1
    accuDistance = 0
    
    for row in range(coset.shape[0]):
        cosetElement = coset[row , :]
        if not isAllZero(cosetElement):
            distance = countOnes(cosetElement)
            minDistance = min(minDistance, distance)
            maxDistance = max(maxDistance, distance)
            accuDistance += distance

    return (minDistance, maxDistance, accuDistance)