import os
import numpy as np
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
    chars = [c for c in seed]
    n = 1
    while len(chars) < start + length:
        for i in range(n, 0, -1):
            chars.append(chars[n+i-2])
        n += 1
    print(''.join(chars))
    return ''.join(chars[start-1:start-1+length])

#TODO look for repeats?

if __name__ == "__main__":
    main()