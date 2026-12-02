import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter

SEQUENCE = "roygbv"

filenames = ["sample2.txt", "input.txt"]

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
    for line in lines:
        newline = rearrange(line)
        print(calcDistance(newline))

def calcDistance(line):
    distance = 0
    current = SEQUENCE[0]
    for next in line:
        distance += calcDistanceTo(current, next)
        current = next
    return distance

def rearrange(line):
    priority = SEQUENCE[0] + SEQUENCE[-1:0:-1]
    return ''.join(sorted(line, key=lambda x: priority.find(x)))

@cache
def calcDistanceTo(current, next):
    currentInd = SEQUENCE.find(current)
    nextInd = (SEQUENCE[currentInd:] + SEQUENCE[:currentInd]).find(next)
    if nextInd == 0:
        return len(SEQUENCE)
    else:
        return nextInd    

if __name__ == "__main__":
    main()