# import astropy #Every time - commented out as I want to only use standard libraries
# import numpy # ALmost certainly more useful this time - commented out as I want to only use standard libraries
import argparse # Realised you need to have data not on github whoops.
from collections import Counter
from math import prod


def ids(x,list):
    """
    Find the 'x' most common item ids in the 'list'.
    """
    counts = Counter(list)
    top_pairs = counts.most_common(x)
    ids = []
    for num, count in top_pairs:
        ids.append(num)

    return ids

def multiply_most_common(a, numbers):
    return prod(ids(a, numbers))

def main():
    """
    This is where the magic happens. This is python-callable
    """

    clue = argparse.ArgumentParser(description="The dial clue for the password prompt")
    clue.add_argument("file", help="This should be a plain text file containing the password clues")
    args = clue.parse_args()

    try:
        with open(args.file, "r") as file:
            rotations = [int(line.strip()) for line in file if line.strip()]
        
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.")
        return

    if not rotations:
        parser.error("no numbers found in the file")

    top_three = Counter(rotations).most_common(3)
    All_items = Counter(rotations).most_common()
    least_common = All_items[::-1][:3]

    if len(top_three) < 3:
        print(f"Warning: only {len(top_three)} distinct number(s) in the file.")

    for number, count in top_three:
        print(f"{number} appears {count} time(s)")

    result = prod(number for number, _ in top_three)
    print(f"The product of the IDs for the most used items (part 1): {result}")

    for number, count in least_common:
            print(f"{number} appears {count} time(s)")

    result2 = prod(number for number, _ in least_common)
    print(f"The product of the IDs for the least used items (part 2): {result2}")


if __name__ == "__main__":
    main()