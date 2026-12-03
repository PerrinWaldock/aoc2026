import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter
from tqdm import tqdm

TREE = "#"
array = []

filenames = [f"sample{n+1}.txt" for n in range(0, 4)] + ["input.txt"]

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
    global array
    array = toArray(lines)
    maxx, maxy = np.shape(array)
    count = 0
    xs, ys = np.indices((maxx-1, maxy-1))
    for (x, y) in tqdm(list(zip(np.ravel(xs), np.ravel(ys)))):
        for size in range(1, min(maxx-x, maxy-y)):
            if isSquare(x, y, size):
                count += 1
    print(count)

def isSquare(x, y, size):
    global array
    xs = [x, x+size, x, x+size]
    ys = [y, y, y+size, y+size]
    return np.all(array[xs, ys] == TREE)

if __name__ == "__main__":
    main()