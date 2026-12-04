import argparse

# Ah ha, I can reuse my day 2 dictionary, excellent.

Colours = {
    "r": "red",
    "o": "orange",
    "y": "yellow",
    "g": "green",
    "b": "blue",
    "v": "violet",
}


def fill(pattern):
    """
    Fill unreadable colours 
    """

    p = len(pattern)
    known = [c for c in dict.fromkeys(pattern) if c is not None]
    candidates = known + [c for c in Colours if c not in known]

    for j in range(p):
        if pattern[j] is not None:
            continue
        left,right = pattern[j-1], pattern[(j+1)%p]
        choice = next(
            (c for c in candidates if p==1 or (c != left and c != right)), candidates[0]
        )

        pattern[j] = choice
    return "".join(pattern)

def money_saver(barcode):
    """
    Finds the shortest possible repeating pattern, relacing the question mark
    with any colour.
    """

    barcode = barcode.strip().lower()
    bad = set(barcode) - set(Colours) - {"?"}
    if bad:
        raise ValueError(f"Unexpected Characters: {sorted(bad)}")

    n = len(barcode)
    if n == 0:
        return ""

    for p in range(1, n+1):
        pattern = [None] * p
        complete = True
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            j = i % p
            if pattern[j] is None:
                pattern[j] = c
            elif pattern[j] != c:
                complete = False
                break

        if complete:
            return fill(pattern),len(fill(pattern))

def full_barcode(barcode):
    """
    Generating the new barcode, in full to the original length
    """

    barcode = barcode.strip()
    pattern,length = money_saver(barcode)
    if not pattern:
        return ""

    reps = -(-len(barcode) // len(pattern))
    return (pattern * reps)[: len(barcode)],length

def barcode_reader(barcode_list):
    """
    I have been inconsistent with getting sperate functions to read files. 
    """

    barcodes = []
    lengths = []
    with open(barcode_list) as f:
        for line in f:
            barcode = line.strip()
            if barcode:
                new_barcode,length = full_barcode(barcode)
                barcodes.append(new_barcode)
                lengths.append(length)
    return barcodes,lengths

def one_mega_barcode(barcode_list):
    """
    There was a mistake, it should have been one simple barcode
    """

    with open(barcode_list) as f:
        barcode = "".join(line.strip() for line in f)

    if not barcode:
        return "", 0

    single_barcode,single_length = full_barcode(barcode)
    return single_barcode,single_length

def main():
    """
    This is where the magic happens. This is python-callable
    """

    barcodes = argparse.ArgumentParser(description="The barcodes that are not readable")
    barcodes.add_argument("file", help="This should be a plain text file containing the barcodes")
    args = barcodes.parse_args()

    if not args.file.endswith(".txt"):
        raise ValueError(f"Expected a .txt file, got: {args.file}")

    try:
        fixed,lengths = barcode_reader(args.file)
        single_fixed,single_length = one_mega_barcode(args.file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find the file: {args.file}")
    
    # for barcode, length in zip(fixed,lengths):
    #     print(barcode, length)
    total = sum(lengths)
    # print(single_fixed)

    print(f"Minimum number of instructions for multiple barcodes (Answer to part 1 is): {total}")
    print(f"Minimum instructions for single barcode (Aanswer to part 2 is): {single_length}")
    print("--------------------------------------------------")
    print(f"Part 1: {total}")
    print(f"Part 2: {single_length}")

if __name__ == "__main__":
    main()