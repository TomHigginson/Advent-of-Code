import argparse, re # This means I have 69 lines - nice

def main():
    """
    This is where the magic happens. This is python-callable
    """
    LocationProgram = argparse.ArgumentParser(description="The location program for the warehouse")
    LocationProgram.add_argument("file", help="This should be a plain text file containing the program")
    args = LocationProgram.parse_args()

    acc = 2026
    instructions = []

    with open(args.file) as f:
        # This opens the file, returns part 1 and preps part 2
        for line in f:
            m=re.match(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?",line.strip())
            if not m: continue

            x,sub,op,y=m.groups()
            x=int(x) if x else None
            sub=int(sub) if sub else None
            y=int(y) if y else None

            instructions.append((x,sub,op,y))

            if op and not (acc<y if op=="<" else acc>y): continue
            acc=acc+x if x is not None else sub-acc

    print("Final item number (solution to part 1):",acc)

    ########################################## Other than preping input, part 2 is all below here: ###########

    ids=[(2026,2026)] # I found there were a metric f-tonne of numbers and it crashed my computer, 
                            # but when printing I saw many were contiguous so intervals sped things up.

    for x,sub,op,y in reversed(instructions): # work backwards to fine starting location(s)
        if not op:
            new=[(a-x,b-x) if x is not None else (sub-b,sub-a) for a,b in (ids if x is not None else ids[::-1])]
            ids=new
            continue

        skip=[]; run=[]
        for a,b in ids:
            lo,hi=(a-x,b-x) if x is not None else (sub-b,sub-a)

            if op=="<":
                if b>=y: skip.append((max(a,y),b))
                if lo<y: run.append((lo,min(hi,y-1)))
            else:
                if a<=y: skip.append((a,min(b,y)))
                if hi>y: run.append((max(lo,y+1),hi))

        if sub is not None: run.reverse()

        ids=[]; i=j=0 
        while i<len(skip) or j<len(run):  #merge overlapping & adjactent intervals
            if j==len(run) or (i<len(skip) and skip[i][0]<=run[j][0]):
                a,b=skip[i]; i+=1
            else:
                a,b=run[j]; j+=1
            if ids and a<=ids[-1][1]+1:
                ids[-1]=(ids[-1][0],max(ids[-1][1],b))
            else: ids.append((a,b))

    print("Number of possible location IDs (Solution to part 2):",sum(b-a+1 for a,b in ids))

if __name__ == "__main__":
    main()