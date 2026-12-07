import argparse
import re 

NUM = r"([+-]?\d+(?:\.\d+)?)"
NAME = r"(\S+)"
PATTERNS = [
    ("at", re.compile(rf"^{NAME} is at {NUM}\s*,\s*{NUM}$")),
    ("offset", re.compile(rf"^{NAME} is {NUM}\s*,\s*{NUM} from {NAME}$")),
    ("between", re.compile(rf"^{NAME} is between {NAME} and {NAME}$")),
]

def read_instructions(puzzle):
    """
    Today it may be easier to have the opening of the file 
    in a function that automatically reads the instructions
    with respect to the regex strings.
    """

    rules = []
    with open(puzzle) as file:
        for raw in file:
            line = raw.strip()
            for kind, pattern in PATTERNS:
                m = pattern.match(line)
                if m:
                    g = m.groups()
                    if kind == "at":
                        rules.append(("at", g[0], (int(g[1]), int(g[2]))))
                    elif kind == "offset":
                        rules.append(("offset", g[0], (int(g[1]), int(g[2]), g[3])))
                    else:
                        rules.append(("between", g[0], (g[1], g[2])))
    return rules

def resolve(rules):
    """
    Find the cooridnates of all locations that it is possible to fine,
    (I don't know if every corridnate location is a known),
    And write them to a single dictionary to call in at the end.
    """

    solved = {}
    #print(rules)
    for kind, name, args in rules:
        if kind == "at":
            coefs, x, y = {name: 1}, args[0],args[1]
        elif kind == "offset":
            dx, dy, base = args
            coefs, x, y = {name: 1}, dx, dy
            coefs[base] = coefs.get(base, 0) - 1
        else:
            a, b = args
            coefs, x, y = {name: (2)}, (0), (0)
            coefs[a] = coefs.get(a, 0) - 1
            coefs[b] = coefs.get(b, 0) - 1

        coefs = {k: (c) for k, c in coefs.items() if c!= 0 }

        for k in [k for k in coefs if k in solved]:
            c = coefs.pop(k)
            other, (ox, oy) = solved[k]
            for j, oc in other.items():
                coefs[j] = coefs.get(j, 0) - c * oc
                if coefs[j] == 0:
                    del coefs[j]
            x, y = x - c * ox, y -  c * oy

        if not coefs:
            continue

        key = next(iter(coefs))
        c = coefs.pop(key)
        coefs = {j: v/c for j, v in coefs.items()}
        x, y = x/c, y/c
        for k, (other, (ox, oy)) in solved.items():
            if key in other:
                oc = other.pop(key)
                for j, v in coefs.items():
                    other[j] = other.get(j, 0) - oc * v
                    if other[j] == 0:
                        del other[j]
                solved[k] = (other, (ox - oc * x, oy - oc * y))
        solved[key] = (coefs, (x,y))

    return {name: point for name, (other, point) in solved.items() if not other}


def main():
    """
    This is where the magic happens. This is python-callable
    """
    
    LocationClue = argparse.ArgumentParser(description="The list of locations that find the shovel")
    LocationClue.add_argument("file", help="This should be a plain text file containing the clues list")
    args = LocationClue.parse_args()

    puzzle = args.file
    rules = read_instructions(puzzle)
    Locations = resolve(rules)
    x, y = Locations["SHOVEL"]
    #x, y = int(x), int(y)
    # print(f" The location of the shovel (pt 1) is: {int{x}, int{y}}")
    print(f" The location of the shovel (pt 1) is: {int(x)},{int(y)}")

    x, y = Locations["X"]
    print(f" The location of the Quantum Uncertainty (pt 2) is: {int(x)},{int(y)}")
    
if __name__ == "__main__":
    main()