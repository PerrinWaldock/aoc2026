import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm
import sys

#not 30,36

filenames = ["input.txt"]#["sample.txt", "input.txt"]
connections = {}
magicCoordinates = {}
targetId = 0

def main():
    global magicCoordinates, targetId
    for filename in filenames:
        if "sample" in filename:
            magicCoordinates = {1: (11,20), 2: (10,22), 3: (12,20)}
            targetId = 7
        if "input" in filename:
            magicCoordinates = {1: (47,30), 2: (29,59), 3: (56,35)}
            targetId = 2026
            
        print(filename)
        lines = getLines(filename)
        mainFunction(lines)
        
def getLines(filename):
    with open(os.path.join(os.path.dirname(__file__), filename)) as f:
        return [line.replace("\n", "") for line in f.readlines()]

def toArray(lines):
    return np.array([list(line) for line in lines])

def mainFunction(lines):
    populateConnections(lines)
    corners, edges, others = sortNodes()
    grid = buildGrid(corners, edges, others)
    if validateGrid(grid):
        orientedGrid, offset = orientGrid(grid)
        target = findTarget(orientedGrid, offset)
        print(target)
    else:
        print("Grid Inconsistent")
    
def buildGrid(corners, edges, others):
    edgeSize = round(np.sqrt(len(connections)))
    arr = np.zeros((edgeSize, edgeSize), dtype=int)
    locations = {} #coordinates by node
    startlocation = (0,0)
    arr[startlocation] = corners.pop()
    locations[arr[startlocation]] = startlocation
    
    location = (1,0)
    arr[location] = list(connections[arr[startlocation]])[0]
    locations[arr[location]] = location
    direction = tupleSubtract(location, startlocation)
    
    while len(locations) < len(connections):
        newneighbours = list(n for n in connections[arr[location]] if not n in locations)

        proposedNode = newneighbours[0]
        proposedNewConnections = [c for c in connections[proposedNode] if not c in locations]
        for alternateNode in newneighbours[1:]:
            alternateNewConnections = [c for c in connections[alternateNode] if not c in locations]
            chooseAlternate = False
            if len(alternateNewConnections) < len(proposedNewConnections):
                chooseAlternate = True
            elif len(alternateNewConnections) == len(proposedNewConnections): #unclear on outermost
                if len(connections[alternateNode]) < len(connections[proposedNode]): #is one an edge
                    chooseAlternate = True
                elif len(connections[alternateNode]) == len(connections[proposedNode]):
                    outerLocation = tupleAdd(tupleAdd(location, direction), unrotate(direction))
                    outerAdjacentNode = arr[outerLocation]
                    if outerAdjacentNode in connections[alternateNode]:
                        chooseAlternate = True
            if chooseAlternate:     
                proposedNode = alternateNode
                proposedNewConnections = alternateNewConnections
                    
        newLocation = tupleAdd(location, direction)
        while not inRange(newLocation, edgeSize) or arr[newLocation] != 0:
            direction = rotate(direction)
            newLocation = tupleAdd(location, direction)
        location = newLocation
        arr[location] = proposedNode
        locations[proposedNode] = location
            
    return arr

def validateGrid(arr):
    isGood = True
    badPoints = []
    goodPoints = []
    for i in range(len(arr)):
        for j in range(len(arr)):
            neighbourPoints = [(i + di, j + dj) for di, dj in [(0,1), (1,0), (0,-1), (-1,0)]]
            neighbourPoints = [p for p in neighbourPoints if inRange(p, len(arr))]
            neighbourValues = set(arr[p] for p in neighbourPoints)
            if not neighbourValues == connections[arr[i,j]]:
                print(arr[i,j], neighbourValues, connections[arr[i,j]])
                badPoints.append((i,j))
                isGood = False
            else:
                goodPoints.append((i,j))
    return isGood
            

def orientGrid(arr):
    arrays = [np.rot90(arr, k) for k in range(0, 4)]
    arrays.extend([np.transpose(a) for a in arrays])
    zeroValue = list(magicCoordinates.keys())[0]
    for array in arrays:
        zeroLoc = np.argwhere(array == zeroValue)[0]
        offset = magicCoordinates[zeroValue] - zeroLoc
        if gridMatches(array, offset):
            return array, offset

def gridMatches(arr, offset):
    # print(offset)
    # print(arr)
    # for value, coord in magicCoordinates.items():
    #     print(value, toTuple(np.argwhere(arr == value)[0] + offset), coord)
    return all(toTuple(np.argwhere(arr == value)[0] + offset) == coord
        for value, coord in magicCoordinates.items())

def findTarget(grid, offset):
    coord = np.argwhere(grid == targetId)[0]
    return coord + offset

def findCenter(startCorner):
    edgeSize = round(np.sqrt(len(connections)))
    node = startCorner
    explored = set()
    exploredNeighbours = set()
    while len(explored) < edgeSize//2:
        explored.add(node)
        neighbours = list(n for n in connections[node] if not n in exploredNeighbours)
        exploredNeighbours.update(neighbours)
        intersections = connections[neighbours[0]].copy()
        intersections.remove(node)
        for neighbour in neighbours[1:]:
            intersections = intersections.intersection(connections[neighbour])
        if len(intersections) > 1:
            print(intersections)
            return None
        node = list(intersections)[0]
    return node  

def sortNodes():
    corners = []
    edges = []
    others = []
    for node, connected in connections.items():
        if len(connected) == 2:
            corners.append(node)
        elif len(connected) == 3:
            edges.append(node)
        else:
            others.append(node)
    return corners, edges, others

def populateConnections(lines):
    global connections
    connections = {}
    for line in lines:
        source, others = line.split("-")
        others = others.split(",")
        for other in others:
            addConnection(int(source), int(other))

def addConnection(a, b):
    global connections
    if not a in connections:
        connections[a] = set()
    connections[a].add(b)
    if not b in connections:
        connections[b] = set()
    connections[b].add(a)
    
def toTuple(arr):
    return tuple(a for a in arr)
 
def tupleSubtract(t1, t2):
    return tuple(a - b for a, b in zip(t1, t2))

def tupleAdd(t1, t2):
    return tuple(a + b for a, b in zip(t1, t2))

def rotate(t):
    rotationMatrix = [[0, -1],[1, 0]]
    return tuple(round(n) for n in np.dot(rotationMatrix, t))

def unrotate(t):
    rotationMatrix = [[0, 1],[-1, 0]]
    return tuple(round(n) for n in np.dot(rotationMatrix, t))

def inRange(t, size):
    return 0 <= t[0] < size and 0 <= t[1] < size

def printGrid(arr):
    for row in arr:
        for x in row:
            print(f"{x:5}", end="")
        print("")

if __name__ == "__main__":
    print(rotate((1,0)))
    main()