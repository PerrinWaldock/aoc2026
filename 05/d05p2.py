import os
import numpy as np
from functools import cache
from collections import namedtuple, Counter, deque
from tqdm import tqdm
import sys

filenames = ["sample.txt", "input.txt"]
buttons = []

sys.setrecursionlimit(100000)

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
    for line in lines:
        print(line)
        print(sumReachableNumbers(line))
    
def sumReachableNumbers(line):
    findReachableNumbers.cache_clear()
    global buttons
    buttons = [b.replace('[', '').replace(']', '') for b in line.split()]
    bestSum = 0
    for steps in range(3, 10000):
        numbers = findReachableNumbers(0, steps)
        currentSum = sum(numbers)
        if currentSum == bestSum:
            break
        else:
            bestSum = currentSum
    return bestSum

@cache
def findReachableNumbers(number, steps):
    global buttons
    numbers = set([number])
    for button in buttons:
        n = performButton(number, button)
        numbers.add(n)
    if steps > 1:
        for n in list(numbers):
            ns = findReachableNumbers(n, steps - 1)
            numbers.update(ns)
    return numbers

@cache
def performButton(number, button):
    if button == "oct":
        retval = int(format(number, 'o'))
    elif button == "bksp":
        retval = int(number) // 10
    elif button[0] == "*":
        retval = int(number)*int(button[1:])
    elif button[0] == "/":
        retval = int(number)//int(button[1:])
    elif button[1:3] == "->":
        retval = int(str(number).replace(button[0], button[3]))
    else:
        retval = int(str(number) + button)
    
    if retval >= 10000:
        return number
    else:
        return retval


if __name__ == "__main__":
    main()