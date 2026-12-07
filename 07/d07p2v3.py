import os
import numpy as np
from sympy import symbols, sympify, solve

filenames = ["input.txt"]

#TODO could solve this by constant string replacement?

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
    equation = {'X': 1, '': np.array([0,0])}
    while len(equation) > 1:
        print(equation)
        key = next(k for k in equation.keys() if k != '')
        foundKey = False
        for line in lines:
            splits = line.split()
            if key in splits:
                foundKey = True
                break
        
        if not foundKey:
            print(f"{key} not found!")
            return None
        
        factor = equation.pop(key)
        if "at" in splits:
            val = np.array([int(x) for x in splits[-1].split(",")])
            equation[''] = equation[''] + (val*factor)
        elif "from" in splits:
            lines.remove(line)
            lines.append(line)
            val = np.array([int(x) for x in splits[-3].split(",")])
            if not splits[0] in equation:
                equation[splits[0]] = 0
            if not splits[-1] in equation:
                equation[splits[-1]] = 0
            
            if key == splits[0]:
                equation[''] = equation[''] + (val*factor)
                equation[splits[-1]] += factor
            else:
                equation[''] = equation[''] - (val*factor)
                equation[splits[0]] += factor
        elif "between" in splits:
            lines.remove(line)
            # lines.append(line) #TODO turn this into some sort of search algorithm
            if not splits[0] in equation:
                equation[splits[0]] = 0
            if not splits[-1] in equation:
                equation[splits[-1]] = 0
            if not splits[-3] in equation:
                equation[splits[-3]] = 0
                
            if key == splits[0]:
                equation[splits[-1]] += 0.5*factor
                equation[splits[-3]] += 0.5*factor
            if key == splits[-1]:
                equation[splits[0]] += 2*factor
                equation[splits[-3]] += -1*factor
            if key == splits[-3]:
                equation[splits[0]] += 2*factor
                equation[splits[-1]] += -1*factor
        else:
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            return None
        for k in list(equation.keys()):
            if k != '' and equation[k] == 0:
                equation.pop(k)
    
    print(equation)

def usefulness(line):
    if "at" in line:
        return 0
    elif "from" in line:
        return 1
    else:
        return 2


if __name__ == "__main__":
    main()