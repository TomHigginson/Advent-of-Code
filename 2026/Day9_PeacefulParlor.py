import argparse
from array import array
from collections import deque

DIRECTION = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE  =  {"U": "D", "D": "U", "L": "R", "R": "L"}

SHAPES = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}

COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
BIT = {s: 1 << i for i, s in enumerate(SHAPES)} # shapes to numbers to speed up processing
SHAPE_OF = {b: s for s, b in BIT.items()}
LINKS = {d: sum(BIT[s] for s in SHAPES if d in SHAPES[s]) for d in DIRECTION}
DIR_BIT = {d: 1 << i for i, d in enumerate(DIRECTION)}
POP = bytes(bin(n).count("1") for n in range(64))
TILE = {"#": 0, ".": 63, **BIT}

class Board:
    def __init__(self,text):
        """
        builds the board from the input
        """

        w = self.width = len(text.split()[0]) + 2
        self.step = {d: dr * w + dc for d, (dr, dc) in DIRECTION.items()}
        padded = "#" * w + "".join(f"#{line}#" for line in text.split()) + "#" * w
        self.grid, self.edges = bytearray(TILE[ch] for ch in padded), bytearray(len(padded))
        self.end, self.size = array("i", range(len(padded))), array("i", [1]) * len(padded)
        self.tables, self.trail = (self.grid, self.edges, self.end, self.size), array("i")
        self.total, self.loops, self.guesses = len(padded) - padded.count("#"), False, 0
        
    def change(self, table, i, value):
        """
        Change the part, but record previous so it's 'quick' to undo
        """
        self.trail.extend((table, i, self.tables[table][i]))
        self.tables[table][i] = value

    def undo(self, mark):
        """
        Undo every change made since the marked entry
        """

        while len(self.trail) > mark:
            old, i, table = self.trail.pop(), self.trail.pop(), self,trail.pop()
            self.tables[table][i] = old
        
    def fits(self, i):
        """
        Checks to see if the shape can go in the slot
        """ 

        options = self.grid[i]
        for d, step in self.step.items():
            j, back = i + step, LINKS[OPPOSITE[d]]
            small_loop = (self.loops and not self.edges[i] & DIR_BIT[d] and POP[self.edges[i]] < 2 and self.end[i] == j and self.size[i] < self.total)
            if not self.grid[j] & back or small_loop:
                options &= ~LINKS[d]
            elif not self.grid[j] & ~back:
                options &= LINKS[d]
        return options

    def link(self, i, d, todo):
        """
        Check chain ends and missing tiles
        """
        if self.edges[i] & DIR_BIT[d]:
            return True
        j = i + self.step[d]
        self.change(1, i, self.edges[i] | DIR_BIT[d])
        self.change(1, j, self.edges[j] | DIR_BIT[OPPOSITE[d]])
        a, b, joined = self.end[i], self.end[j], self.size[i] + self.size[j]
        if a == b:
            return self.size[1] == self.size[j]
        for x, y in ((a,b), (b,a)):
            self.change(2, x, y)
            self.change(3, x, joined)
        todo.extend((a,b))
        return True

    def place(self, i, options, todo):
        """
        Set tile options and queue neightbours
        """

        self.change(0, i, options)
        todo.extend (i + s for s in self.step.values())
        return not (self.loops and options in SHAPE_OF) or all(self.link(i, d, todo) for d in SHAPES[SHAPE_OF[options]])

    def narrow(self, todo):
        """
        Remove shapes that can't fit.
        """

        while todo:
            i = todo.popleft()
            if self.grid[i] and (keep := self.fits(i)) != self.grid[i] and (not keep or not self.place(i, keep, todo)):
                return False
        return True

    def solving(self):
        """
        Fill every tile the rules force (pt. 1)
        """
        self.narrow(deque(range(len(self.grid))))
        del self.trail[:]

    def solving_pt2(self):
        """
        The same as for before but this now gives the solution for a closed loop.
        """

        self.solving()
        open_cost, self.loops, todo = self.cost(), True, deque()
        if not (all(self.place(i, o, todo) for i, o in enumerate(self.grid) if o in SHAPE_OF) and self.narrow(todo)):
            return open_cost, None

        stack = array("i")
        while undecided := [i for i, o in enumerate(self.grid) if POP[o] > 1]:
            i = min(undecided, key=lambda i:POP[self.grid[i]])
            stack.extend((i, self.grid[i], len(self.trail)))

            while stack: 
                i, left, mark = stack[-3:]
                self.undo(mark)
                if not left:
                    del stack[-3:]
                    continue
                shape = left & -left
                stack[-2] = left - shape
                if self.place(i, shape, todo := deque()) and self.narrow(todo):
                    break
            else:
                return open_cost, None
        return open_cost, self.cost()

    def cost(self):
        """
        Returns the printing cost of every tile.
        """

        return sum(COSTS[SHAPE_OF[o]] * (i // self.width + 1000 * (i % self.width -1)) for i, o in enumerate(self.grid) if o in SHAPE_OF) 

def main():
    """
    This is where the magic happens. This is python-callable
    """
    
    mainboard = argparse.ArgumentParser(description="The board for the ice cream machine")
    mainboard.add_argument("file", help="This should be a plain text file containing the board")
    args = mainboard.parse_args()

    with open(args.file) as file:
        board = Board(file.read())
    openloop, closedloop = board.solving_pt2()
    print(f"The printing cost is for all known parts is (solution to part 1): {openloop}.")
    print(f"The printing cost for a complete loop is (solution to part 2): {closedloop}.")

if __name__ == "__main__":
    main()