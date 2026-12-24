import os
import numpy as np
import math
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm

OFFSET = 100000000000000

filenames = ["sample.txt", "input.txt"] # edebcaac

def main():
    for filename in filenames:
        print(filename)
        lines = getLines(filename)
        mainFunction(lines)
        
def getLines(filename):
    with open(os.path.join(os.path.dirname(__file__), filename)) as f:
        return [line.replace("\n", "") for line in f.readlines()]

def toArray(lines):
    return np.array([list(line) for line in lines])

def mainFunction(lines):
    seed, start, length = getParameters(lines)
    password = getPassword(seed, start, length)
    print(password)

def getParameters(lines):
    for line in lines:
        if "Seed" in line:
            seed = line.split()[-1]
        if "start" in line:
            start = int(line.split()[-1])
        if "length" in line:
            length = int(line.split()[-1])
    return seed, start + OFFSET, length

def getPassword(seed, start, length):
    positions = [start + x for x in range(length)]
    indices = [getCharPosition(len(seed), n) for n in positions]
    chars = [seed[i-1] for i in indices]
    return ''.join(chars)

#most of the letters aren't important. Skip them. Only populate the ones that are needed with recursion.
def getCharPosition(seedSize, n):
    if n <= seedSize:
        return n
    b = findBlock(seedSize, n)
    blockEnd = b * (b + 1) // 2 + seedSize
    blockPosition = blockEnd - n
    newn = b + blockPosition
    return getCharPosition(seedSize, newn)

def findBlock(seedSize, n):
    return int(math.ceil((np.sqrt(1 + 8*(n - seedSize)) - 1)/2))

if __name__ == "__main__":
    main()