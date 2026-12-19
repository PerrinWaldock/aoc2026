import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm

#TODO mix search with deterministic
#if along edge, must continue along edge (including obstructions/other traced)
#once everything is filled, branch between different fill alternatives. If fill is impossible, retract

filenames = ["sample1.txt", "sample2.txt", "sample3.txt", "input.txt"]
basePrintTimes = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
XFACTOR = 1000
YFACTOR = 1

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
    arr = np.transpose(toArray(lines))
    changed = True
    while changed:
        changed &= fillTraces(arr)
    printArray(np.transpose(arr))
    time = calculatePrintTime(arr)
    print(time)

def calculatePrintTime(arr):
    xs, ys = np.indices(np.shape(arr))
    times = [calculatePrintTimeForSquare(x, y, arr) for x, y in zip(np.ravel(xs), np.ravel(ys))]
    return np.sum(times)

def calculatePrintTimeForSquare(x, y, arr):
    baseTime = basePrintTimes[arr[x,y]]
    positionFactor = (1 + x*XFACTOR + y*YFACTOR)
    return baseTime * positionFactor

def fillTraces(arr):
    xs, ys = np.indices(np.shape(arr))
    changed = False
    for x, y in zip(np.ravel(xs), np.ravel(ys)):
        changed |= fillSquare(x, y, arr)
    return changed

def fillSquare(x, y, arr):
    if arr[x,y] != '.':
        return False
    obstructions = findObstructions(x, y, arr)
    if len(obstructions) == 2:
        corner = np.sum(obstructions, axis=0)
        if np.array_equal(corner, (1,1)):
            arr[x,y] = 'J'
            return True
        elif np.array_equal(corner, (-1,1)):
            arr[x,y] = 'L'
            return True
        elif np.array_equal(corner, (1,-1)):
            arr[x,y] = '7'
            return True
        elif np.array_equal(corner, (-1,-1)):
            arr[x,y] = 'F'
            return True
        elif np.array_equal(corner, (0,0)):
            edge = np.sum(np.abs(obstructions), axis=0)
            if np.array_equal(edge, (2, 0)):
                arr[x,y] = '|'
                return True
            elif np.array_equal(edge, (0, 2)):
                arr[x,y] = '-'
                return True
    connections = findConections(x, y, arr)
    if len(connections) == 2:
        corner = np.sum(connections, axis=0)
        if np.array_equal(corner, (1,1)):
            arr[x,y] = 'F'
            return True
        elif np.array_equal(corner, (-1,1)):
            arr[x,y] = '7'
            return True
        elif np.array_equal(corner, (1,-1)):
            arr[x,y] = 'L'
            return True
        elif np.array_equal(corner, (-1,-1)):
            arr[x,y] = 'J'
            return True
        elif np.array_equal(corner, (0,0)):
            edge = np.sum(np.abs(connections), axis=0)
            if np.array_equal(edge, (2, 0)):
                arr[x,y] = '-'
                return True
            elif np.array_equal(edge, (0, 2)):
                arr[x,y] = '|'
                return True
    return False

def findObstructions(x, y, arr):
    return [np.array([dx, dy]) for dx, dy in zip((-1, 1, 0, 0), (0, 0, -1, 1)) if isObstruction(x, y, dx, dy, arr)]

def findConections(x, y, arr):   
    return [np.array([dx, dy]) for dx, dy in zip((-1, 1, 0, 0), (0, 0, -1, 1)) if isConnection(x, y, dx, dy, arr)]

def isObstruction(x, y, dx, dy, arr):
    shape = np.shape(arr)
    X = x + dx
    Y = y + dy
    if (X < 0 
        or X >= shape[0] 
        or Y < 0 
        or Y >= shape[1]):
        return True
    char = arr[X,Y]
    return (char == "#"
            or (dx < 0 and char in ('|', '7', 'J'))
            or (dx > 0 and char in ('|', 'F', 'L'))
            or (dy > 0 and char in ('-', '7', 'F'))
            or (dy < 0 and char in ('-', 'J', 'L')))

def isConnection(x, y, dx, dy, arr):
    X = x + dx
    Y = y + dy
    shape = np.shape(arr)
    if not (0 <= X < shape[0]
            and 0 <= Y < shape[1]):
        return False
    char = arr[X,Y]
    return ( dx < 0 and char in ('-', 'F', 'L')
                or dx > 0 and char in ('-', '7', 'J')
                or dy > 0 and char in ('|', 'L', 'J')
                or dy < 0 and char in ('|', '7', 'F') 
            )

def printArray(arr):
    for row in arr:
        print(''.join(row))

if __name__ == "__main__":
    main()