import random

def printArray(array):
    for i in array:
        print(i)

def printDic(dic):
    for key, value in dic.items():
        print(f"{key}, {value}")


def generate7BitVectors():
    vectors = []
    for i in range(2**7):
        if i == 0 or (i & (i - 1)) == 0:
            continue
        binary = format(i, '07b')
        vectors.append(binary)
    return vectors

def generateDatawordErrorVectors():
    datawordErrors = []
    for i in range(64):
        temp = [0] * 64
        temp[i] = 1
        datawordErrors.append(temp)
    return datawordErrors

def generatePCEs():
    parityVectors = generate7BitVectors()
    datawordErrorVectors = generateDatawordErrorVectors()

    # a dictionay tracking the map between parity vectors and dataword error vectors
    dic = {}
    random.seed(0)
    for i in datawordErrorVectors:
        vector = random.choice(parityVectors)
        parityVectors.remove(vector)
        dic[vector] = i


    # generate the parity check equation for each parity check bit
    parityCheckEquations = []

    for i in range(7):
        temp = []
        for key, value in dic.items():
            if key[i] == '1':
                bitFlipIndex = value.index(1)
                temp.append(bitFlipIndex)

        parityCheckEquations.append(temp)

    # generate the final parity bit
    parityCheckEquationLast = set(range(64))
    for equation in parityCheckEquations:
        #print(parityCheckEquationLast)
        temp = set(equation)
        #print(temp)
        parityCheckEquationLast.symmetric_difference_update(temp)
        #print(parityCheckEquationLast)
        #print("\n\n")
    parityCheckEquations.append(sorted(parityCheckEquationLast))    # append the parity check equation of the last parity check bit to the list
    #printArray(parityCheckEquations)

    return parityCheckEquations