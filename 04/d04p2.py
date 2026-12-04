import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from itertools import product
from tqdm import tqdm

COLOURS = "roygbv"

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
    line = "".join(lines)
    print(findSequence(line))

def findSequence(line):
    print(line)
    chars = set(line)
    if "?" in chars:
        chars.remove("?")
    if len(chars) <= 1:
        return 1
    for sequenceLength in range(1,len(line)+1):
        pattern = findCrossSection(line, sequenceLength)
        if pattern is not None:
            print(pattern)
            return len(pattern)
    print(f"Nothing found for {line}")

def findCrossSection(line, window):
    pattern = line[:window]
    line = line[window:]
    while len(line) > 0:
        segment = line[:min(window, len(line))]
        pattern = mergeSegments(pattern, segment)
        if pattern is None:
            return None
        line = line[window:]
    return pattern

def mergeSegments(seg1, seg2):
    output = []
    for a, b, in zip(seg1, seg2):
        if a == b:
            output.append(a)
        elif a == "?":
            output.append(b)
        elif b == "?":
            output.append(a)
        else:
            return None
    if len(seg1) > len(seg2):
        output.extend(seg1[len(seg2):])
    elif len(seg2) > len(seg1):
        output.extend(seg2[len(seg1):])
    return "".join(output)

def sequenceMatches(line, sequence):
    for ind, c in enumerate(line):
        if c != sequence[ind%len(sequence)] and c != "?":
            return False
    return True

if __name__ == "__main__":
    main()