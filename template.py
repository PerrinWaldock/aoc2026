import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm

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
    pass



if __name__ == "__main__":
    main()