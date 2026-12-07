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
    eqns, vars = parseInstructions(lines)
    vars = list(vars)
    symbs = symbols(vars)
    eqs = [sympify(e) for e in eqns]
    relevant = [s for s in symbs if 'Xx' in str(s) or 'Xy' in str(s)]
    solutions = solve(eqs, symbs, dict=True)
    print(solutions)
    
def parseInstructions(lines):
    equations = []
    vars = set()
    for line in lines:
        splits = line.split()
        vars.add(f"{splits[0]}x")
        vars.add(f"{splits[0]}y")
        if "at" in splits:
            val = splits[-1].split(",")
            equations.append(f"{splits[0]}x - {val[0]}")
            equations.append(f"{splits[0]}y - {val[1]}")
        elif "from" in splits:
            val = splits[-3].split(",")
            equations.append(f"{splits[0]}x - {splits[-1]}x - {val[0]}")
            equations.append(f"{splits[0]}y - {splits[-1]}y - {val[1]}")
            vars.add(f"{splits[-1]}x")
            vars.add(f"{splits[-1]}y")
        elif "between" in splits:
            equations.append(f"2 * {splits[0]}x - {splits[-1]}x - {splits[-3]}x")
            equations.append(f"2 * {splits[0]}y - {splits[-1]}y - {splits[-3]}y")
            vars.add(f"{splits[-1]}x")
            vars.add(f"{splits[-1]}y")
            vars.add(f"{splits[-3]}x")
            vars.add(f"{splits[-3]}y")
    return equations, vars

def usefulness(line):
    if "at" in line:
        return 0
    elif "from" in line:
        return 1
    else:
        return 2


if __name__ == "__main__":
    main()