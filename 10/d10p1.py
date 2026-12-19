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
    regions = identifyRegions(lines)
    for region in regions:
        print(len(findRobots(region)))
        print(len(findShelters(region)))
        print("")

def identifyRegions(lines):
    regions = [[]]
    for line in lines:
        if line == "":
            regions.append([])
        else:
            regions[-1].append(line)
    return [toArray(region) for region in regions]

def findRobots(region):
    return np.argwhere(region == '@')

def findShelters(region):
    return np.argwhere(region == 'S')

"""
assumptions
    equal number of shelters to robots
    

1. identify regions (set of coordinates?)
for each region
    turn each region into a series of nodes + distances


write function determining where robots can go given array
write function to move robot
solution:
    brute force:
        try every combination of robots to shelters
edge cases
    is it necessary to partially move robot? maybe?
        first pass assume not
write function to calculate score (product of moves in each region)
"""



if __name__ == "__main__":
    main()