import argparse
from collections import defaultdict


def Finding_Squares(tree_map):
    """
    This will find if a tree is part of a square or not,
    It should filter automatically so it will not count multiple squares.
    We start at (0,0)
     It will take each tree, and see if there is another tree further along in the x-axis.
    If there is, it will find the difference and apply that to the +ve y at the original X.
    the it will find if there is a tree at the new (x,y) and if so you have a new square.
    """
    Squares = []
    Square_count = 0

    Same_x = defaultdict(set)
    for (x,y) in tree_map:
        Same_x[x].add(y)
    
    for (x,y) in tree_map:
        for y2 in Same_x[x]:
            d = y2 - y
            if d <= 0:
                continue
            if (x+d,y) in tree_map:
                if (x+d,y2) in tree_map:
                    Squares.append(((x,y), (x+d,y), (x,y2), (x+d,y2)))
                    Square_count = Square_count + 1
    return Squares,Square_count

def finding_rotated_squares(tree_map):
    """
    Same as for part 1 but now we need the complication of allowing for any type of rotation.
    """
    Squares = []
    Square_count = 0
    for (x,y) in tree_map:
        for (x2, y2) in tree_map:
            t = x2 - x
            d = y2 - y

            if d <= 0 or t < 0: 
                continue
            corner3 = (x + d, y - t)
            corner4 = (x + d + t, y + d - t)
            if corner3 in tree_map and corner4 in tree_map:
                Squares.append(((x,y), (x2, y2), corner3, corner4))
                Square_count = Square_count+1

    return Squares,Square_count
    

def main():
    """
    This is where the magic happens. This is python-callable
    """

    tree_map = argparse.ArgumentParser(description="The forest tree map (puzzle input)")
    tree_map.add_argument("file", help="This should be a plain text file containing the forest map")
    args = tree_map.parse_args()

    try:
        map_coords = {}
        trees = set()

        with open(args.file, "r") as file:
            for row, line in enumerate(file):
                for col, ch in enumerate(line.rstrip("\n")):
                    map_coords[(col,row)] = ch
                    if ch == "#":
                        trees.add((col,row))
    
        
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.")
        return

    square_pt1,square_count_pt1 = Finding_Squares(trees)
    square_pt2,square_count_pt2 = finding_rotated_squares(trees)
    print(f"The cooridnates of the trees in squares are: {square_pt1}")
    print(f"The number squares is (part 1 solution): {square_count_pt1}")

    print(f"The cooridnates of the trees in rotated squares are: {square_pt2}")
    print(f"The number squares is (part 2 solution): {square_count_pt2}")


if __name__ == "__main__":
    main()