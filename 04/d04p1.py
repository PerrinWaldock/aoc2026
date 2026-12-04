import os
import numpy as np
from itertools import product

filenames = ["sample.txt", "input.txt"]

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
    sum = 0
    for line in lines:
        sum += findSequence(line)
    print(sum)

#TODO some sort of sliding window by matching chunks?
def findSequence(line):
    chars = set(line)
    if "?" in chars:
        chars.remove("?")
    if len(chars) <= 1:
        return 1
    for sequenceLength in range(1,len(line)+1):
        permutations = list(product(chars, repeat=sequenceLength))
        for sequence in permutations:
            if sequenceMatches(line, sequence):
                print(line, sequence)
                return len(sequence)
    print(f"Nothing found for {line}")

def sequenceMatches(line, sequence):
    for ind, c in enumerate(line):
        if c != sequence[ind%len(sequence)] and c != "?":
            return False
    return True

if __name__ == "__main__":
    main()