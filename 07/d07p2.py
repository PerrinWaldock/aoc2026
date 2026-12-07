import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm

filenames = ["input.txt"]

instructions = {}
alternateInstructions = {}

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
    lines = sorted(lines, key=usefulness)
    parseInstructions(lines)
    coord = evaluate("X")
    print(coord)

def parseInstructions(lines):
    evaluate.cache_clear()
    global instructions
    for line in lines:
        splits = line.split()
        key = splits[0]
        if not key in instructions:
            instructions[key] = []
        instructions[key].append(line)
        
    for line in lines:
        splits = line.split()
        if "from" in line:
            otherkeys = [splits[-1]]
        elif "between" in line:
            otherkeys = [splits[-1], splits[-3]]
        else:
            otherkeys = []
        for key in otherkeys:
            # if key in instructions:
            #     continue
            if not key in alternateInstructions:
                alternateInstructions[key] = []
            alternateInstructions[key].append(line)

def usefulness(line):
    if "at" in line:
        return 0
    elif "from" in line:
        return 1
    else:
        return 2
    
@cache
def evaluate(key):
    if key in instructions:
        instruction = instructions[key].pop()
        if len(instructions[key]) == 0:
            instructions.pop(key)
        if "at" in instruction:
            return tuple(int(x) for x in instruction.split()[-1].split(","))
        elif "from" in instruction:
            delta = tuple(int(x) for x in instruction.split()[-3].split(","))
            originKey = instruction.split()[-1]
            alternateInstructions[originKey].remove(line)
            if len(alternateInstructions[originKey]) == 0:
                alternateInstructions.pop(originKey)
            origin = evaluate(originKey)
            return tupleAdd(origin, delta)
        elif "between" in instruction:
            splits = instruction.split()
            key1 = splits[-1]
            key2 = splits[-3]
            alternateInstructions[key1].remove(instruction)
            if len(alternateInstructions[key1]) == 0:
                alternateInstructions.pop(key1)
            alternateInstructions[key2].remove(instruction)
            if len(alternateInstructions[key2]) == 0:
                alternateInstructions.pop(key2)
            p1 = evaluate(key1)
            p2 = evaluate(key2)
            return tupleDivide(tupleAdd(p1, p2), 2)
    elif key in alternateInstructions:
        line = alternateInstructions[key].pop()
        if len(alternateInstructions[key]) == 0:
            alternateInstructions.pop(key)
        if "from" in line:
            delta = tuple(int(x) for x in line.split()[2].split(","))
            originKey = line.split()[0]
            origin = evaluate(originKey)
            return tupleSubtract(origin, delta)
        elif "between" in line:
            splits = line.split()
            key1 = splits[-1]
            key2 = splits[-3]
            midKey = splits[0]
            if key == key1:
                originKey = key2
            elif key == key2:
                originKey = key1
            alternateInstructions[originKey].remove(line)
            instructions[midKey].remove(line)
            mid = evaluate(midKey)
            origin = evaluate(originKey)
            delta = tupleSubtract(mid, origin)
            return tupleAdd(origin, tupleMultiply(delta, 2))
    else:
        print(f"No remaining information on {key}")
 
def tupleSubtract(t1, t2):
    return tuple(a - b for a, b in zip(t1, t2))

def tupleAdd(t1, t2):
    return tuple(a + b for a, b in zip(t1, t2))
 
def tupleDivide(t1, divisor):
    return tuple(a // divisor for a in t1)
 
def tupleMultiply(t1, factor):
    return tuple(a * factor for a in t1)

if __name__ == "__main__":
    main()