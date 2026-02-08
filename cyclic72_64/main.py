import random
import numpy as np
import generateG as genG
import generateH as genH
import coset

np.set_printoptions(linewidth=200)

def generateNoise(errorFreeCodeword):
    index = random.randint(0, 71)
    errorFreeCodeword[index] ^= 1
    return index

def checkG_H(G, H):
    result = np.dot(G, H.T) % 2
    assert np.all(result == 0), "G & H check fails!"

generatorMatrix = genG.generateGeneratorMatrix()  # generate generator matrix 64 * 72

for i, G in enumerate(generatorMatrix):
    print(f"\nCyclic(72,64) G #{i}:\n")
    print(np.array2string(G, threshold=np.inf))

    parityCheckMatrix = genH.generatePCMatrix(G, 72, 64) # generate parity check matrix 8 * 72
    print(f"\nCyclic(72,64) H #{i}:\n{parityCheckMatrix}")  

    dataword = np.random.randint(0, 2, 64, dtype=int)
    codeword = np.dot(dataword, G) % 2    # encode the dataword to codeword
    print(codeword.shape)

    checkG_H(G, parityCheckMatrix)  # check if G & H are generated correctly


    # simple error detection test because minimum code distance == 2
    random.seed()
    counter = 0
    for i in range(10000):
        index = generateNoise(codeword)  # noise

        # decode
        codewordT = codeword.T  
        syndrome = np.dot(parityCheckMatrix, codewordT) % 2
        if not np.all(syndrome == 0):
            counter += 1
        
        # do error correction manullay to make the test continue
        codeword[index] ^= 1

    if(counter == 10000):
        print("Test Passed!")


    # --------------------- Coset Coding 1 - My Method --------------------- #
    zeroCoset = coset.generateZeroCoset(parityCheckMatrix)
    '''
    # extract each coset element in the zero coset & check if all of them map to same syndrome
    for i in range(zeroCoset.shape[0]):
        cosetElement = zeroCoset[i , :]
        syndromeCoset = np.dot(generatorMatrix, cosetElement.T) % 2
        print(syndromeCoset)
    '''
    # find the maximum and minimum distance between codewords in a single coset
    # these two distances should be same for every coset because the constant vector added to every codeword in zero coset
    # to make another different coset will not change the distance between codewords
    minDistance, maxDistance, accuDistance = coset.findDistance(zeroCoset)
    print(f"Min Distance of codewords in each coset is: {minDistance}")
    print(f"Max Distance of codewords in each coset is: {maxDistance}")
    print(f"Avg Distance of codewords in each coset is: {accuDistance / 256:.2f}")

    # generate another coset
    anotherCoset, dataword = coset.generateAnotherCoset(zeroCoset)

    # extract each coset element in the new coset & check if all of them map to same syndrome == i.e. the dataword mapped to this coset
    for i in range(anotherCoset.shape[0]):
        cosetElement = anotherCoset[i , :]
        syndromeCoset = np.dot(G, cosetElement.T) % 2
        if not np.array_equal(syndromeCoset, dataword):
            print("Coset Syndrome Test Failed")



    # --------------------- Coset Coding 2 - Paper Method --------------------- #
    Gsharp = coset.generateGSharp(G)  # generate G#
    '''
    # verify if Gsharp is correct, i.e. it should generate a 64 * 64 identity matrix after dot product with G
    # syndromes generateed by the paper's decoding method should be the same as datawords

    temp_verified = np.dot(Gsharp, generatorMatrix.T) % 2
    print(temp_verified.shape)
    print(np.array2string(temp_verified, threshold=np.inf))
    '''
    dataword1 = np.random.randint(0, 2, 64, dtype=int) # dataword in memory
    dataword2 = np.random.randint(0, 2, 64, dtype=int) # new dataword to be written
    codeword1 = np.dot(dataword1, Gsharp)   # codeword in memory
    codeword2 = np.dot(dataword2, Gsharp)   # new codeword to be written

    '''
    # this confirms that G# takes the datawords and map datawords to different cosets indicated by dataword themselves
    # this also confirms my method is correct
    syndrome1 = np.dot(generatorMatrix, codeword1.T) % 2
    syndrome2 = np.dot(generatorMatrix, codeword2.T) % 2
    print(dataword1)
    print(dataword2)
    print(syndrome1)
    print(syndrome2)
    '''

    translateCosetLeader = coset.getTransCosetLeader(zeroCoset, codeword1, codeword2)
    newCodeWord2 = (translateCosetLeader + codeword1) % 2   #  optimal coset candidate
    newSyndrome2_My = np.dot(G, newCodeWord2.T) % 2       # decode using my method
    newSyndrome2_Paper = np.dot(newCodeWord2, G.T) % 2    # decode using paper's method

    # verify the correctness of the optimal coset candidate
    syndrome2 = np.dot(G, codeword2.T) % 2
    if np.array_equal(newSyndrome2_My, newSyndrome2_Paper) and not np.array_equal(newSyndrome2_My, syndrome2):
        print("Same Coset Test Failed!")

    if np.array_equal(newSyndrome2_My, newSyndrome2_Paper) and np.array_equal(newSyndrome2_My, dataword2):
        print("Decode Successfully!")
    else:
        print("Decode Failed!")