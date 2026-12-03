import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter
from tqdm import tqdm

TREE = "#"
array = []

#sample5: 6
#sample6: 6
#sample7: 5
#sample8: 196 

filenames = [f"sample{n+1}.txt" for n in range(4, 8)] + ["input.txt"]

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
        for dx in range(0, maxx-x):
            if y - dx < 0:
                break
            for dy in range(1, maxy-y):
                if y + dy >= maxy: 
                    break
                if x + dy + dx >= maxx:
                    continue
                if isSquare(x, y, dx, dy):
                    count += 1
    print(count)


def isSquare(x, y, dx, dy):
    global array
    inds = [(x,y), (x+dx,y+dy), (x+dy,y-dx), (x+dy+dx,y+dy-dx)]
    return all(array[a,b] == TREE for a,b in inds)

if __name__ == "__main__":
    main()