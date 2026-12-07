import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm

filenames = ["sample.txt", "input.txt"]
connections = {}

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
    populateConnections(lines)
    corners, edges, others = sortNodes()
    print(findCenter(corners.pop()))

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
            addConnection(source, other)

def addConnection(a, b):
    global connections
    if not a in connections:
        connections[a] = set()
    connections[a].add(b)
    if not b in connections:
        connections[b] = set()
    connections[b].add(a)
 

if __name__ == "__main__":
    main()