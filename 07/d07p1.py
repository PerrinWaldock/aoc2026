import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm

filenames = ["sample.txt", "input.txt"]

instructions = {}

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
    parseInstructions(lines)
    coord = evaluate("SHOVEL")
    print(coord)

def parseInstructions(lines):
    evaluate.cache_clear()
    global instructions
    for line in lines:
        elements = line.split()
        instructions[elements[0]] = " ".join(elements[1:])

@cache
def evaluate(key):
    instruction = instructions[key]
    if "at" in instruction:
        return tuple(int(x) for x in instruction.split()[-1].split(","))
    elif "from" in instruction:
        delta = tuple(int(x) for x in instruction.split()[1].split(","))
        originKey = instruction.split()[-1]
        origin = evaluate(originKey)
        return tupleAdd(origin, delta)
    elif "between" in instruction:
        splits = instruction.split()
        key1 = splits[-1]
        key2 = splits[-3]
        p1 = evaluate(key1)
        p2 = evaluate(key2)
        return tupleDivide(tupleAdd(p1, p2), 2)
        
 
def tupleSubtract(t1, t2):
    return tuple(a - b for a, b in zip(t1, t2))

def tupleAdd(t1, t2):
    return tuple(a + b for a, b in zip(t1, t2))
 
def tupleDivide(t1, divisor):
    return tuple(a // divisor for a in t1)

if __name__ == "__main__":
    main()