This is where I will submit my advent of code attempts

# 2026: Presents for Christmas

Again this year I am using commandline implimentation. For running the code please do the following:

activate your python environment, e.g.
```
conda activate advent-of-code
```

Make sure these dependencies are installed (to make life hard I do not have a requirements file since I have many redundant requirements installed in this environment):
*As of currently only standard packages are required*

Then to run simply do:

```
python [path to script] [path to puzzle input]
```

Parts 1 and 2 should automatically be given to you in the terminal.

## Day 1: Dusty Shed

Essentially orders the list from most to least likely and finds the 3 most and 3 least likely, then multiplies them for the answer. 
Technically, since part 1 was only the 3 most common and I did not want to rewrite anything, it finds the 3 most likely first and then orders it so it can find the 3 least likely.

Only sad point of this is that I've commented out astropy and numpy to try and use only standard python libraries.

## Day 2: Travelling Robot

Creates a library for the colours, which I may make into a visulization if I can find the time. Then calculates the distance traveled from the originally instructions and the longest possible path by adjustung the instructions to create the furthest path. I was silly originally as I had set a waypoint of the same colour you're already on to be a distance of 0. This means a quick botch job to fix it. Also it seems you have to start at "r" or "red" which I eventually found out - I either didn't read it properly ot it was not clear. Eitherway could have been quicker. 

## Day 3: Foggy Forest

Originally making sure each square was only counted once was a bit annoying since any tree could be part of any number of squares so my original idead did not work: Is tree in Square? -> yes -> Add to count. Checked all? -> yes -> divide total by 4. Instead taking each tree and only looking in the positive x then positive y means, by definition all squares are only checked once as there is only one vertex that will have both positive x and positve y.

I wanted to build on my part one for part two without a completely new function but I found that it was easier to do a new function by letting every "tree" see every other "tree" then work out if it forms part of a square.

## Day 4: Perilous Pier

I broke this down into several functions. One that reads the file and calls everything else in, one to find the shortest possible repeating pattern by looking at mapping the same latters to each other; one that handles the unreadable letters; and one to build the fill barcode back up, turns out the last was not useful - I thought it may have been for part 2. 

I found part 2 very nice to just create a new short function to add on to part 1. Because I decided to open the file in a sperate function rather than in main() today, I was able to create a second function that opens it as one single string and then apply the functions I had already made that look at each string 'line' created.

## Day 5: Rhythmic Factory

A case of building up a program from the ground up, essentially. Each button is defined in its own function and I also included a case for negative numbers. Then once the different types of buttons had been defined it was a case of allowing them to be implimented correctly. I used regex to identify the available buttons, identify the numbers and finds the replace A with B button to split it correctly. 

Part 2 was chaning the constraint so I adapted main() to account for this different constraint rather than creating a new function.

# Day 6

This feels like it could be useful as a set up to have custom lights on a christmas tree (Which Matt Parker has a YouTube video on). Anyway I use a bredth-first search to place a light where a neighbouring node is "completed". Since external nodes count as "complete" we can start at a corner. If the light placement leads to a deadend, it will take a backwards step.

Part 2 implements a rotation based on 3 set light positions, It feels like there are only 4 possibilities so we could brute force it, but that is not in the spirit so we convert to a cooridnate system, apply the fixed lighting positions and return the new 'middle' light.

# Day 7

Finally a good usecase of regex. I used regex to put all the clues into the three possible catagories: "at" location, "offset" from location, or "between" locations. Then every clue can be solved simultaneously to get the positions of the points. Then check the solution for whichever item we want.

This means Part 2 was a simple addition, since we are just looking for the quantum uncertainty instead of the shovel, it was a case of replacing one word.

# Day 8

I decided to use classes, it not overly necessary but I have not used them yet. Part 1 was relatively simple, where I did what the instructions said, in a not too fancy way. The only main thing was that I kept the entire password length in the memory. 

Part 2 punishes keeping the full string in the memory. I changed the Password Class to work backwards, the string length is 5 + n(n-1)/2 at the nth step. I want ~n^2 > offset+original (so use isqrt to speed up solving, checks and + 1 if under) to get the step I added the password in. Then it finds which added letter number it was and where it was copied from all the way back to the starting string. It works for every number and the isqrt means it's at most 2 simple calcualtions away from finding the added letter.

# Day 9

Part 1 was not too bad, because there are set rules and if we cannot intuit the piece from what is already filled in, neighbours limit what can be placed so as with the example I use the neighbouting peieces to see what must be placed, ruling out possible pieces from what is already on the board. When a tile changes, the neightbours are rechecked to see if I can now place a piece.

Part 2 was more challenging, my initial method was slow and memory intensitve as it saved a copy of the board for every guess so to improve memory storage I used bytearrays and made an undo list of values changed, so if I need to go back as I can't complete a loop I don't need to start from the beginning or save every version of the board. 

# Day 10

I found I got stuck on the second region for Part 1, because there were so many robots. I decided to do a BFS search to find the shortest possible path from each robot to each shelter then the Hungarian algorithm to find the optial robot-shelter solutions and a conflict-based search to make sure robots don't crash (I think this was unlikely but decided to include it anyway). 

Part 2 was also a difficult one originally, I ended up using my optimal solution of part 1 to use an A* algorithm for the combined positions, and the BFS best possible to give the heuristic to find the shortest sequence. It's still quite slow so I have enabled a workings flag so the user can see the progress (i.e. the region it is currently on)

# Day 11

Part 1 was literally just reading the instructions directly from the input, so it was not too complicated, working down the list.

Part 2 seriouly turned up the heat, a naieve working backwards to find the possible starting IDs did not work due to huge number of ids to look at. When printing the ids that were getting added I realised there was a lot of contiguous IDs so I used intervals to reduce the holding space whilst still making sure duplicate IDs were not added - I was not sure if this was possible and couldn't be bothered to calculate/check it. 

# 2025: Decorate the North Pole

## Day 1: Secret Entrance

Not too bad, I decided to use argparse to make it command line executable which is usually a nice skill to know.

## Day 2: Gift Shop

A good friend Regex returns, which made this a suprisingly simple problem. I accidently solved part 2 first so got the worng answer initally when trying to solve part 1 and didn't realise.

## Day 3: Lobby


# 2024: Finding the Chief Historian

## Day 1: Historian Hysteria

This problem boils down to list comparisons. I decided to use a python script for this since I wanted to try and create a bubble sorting algorithm, which is something I probably wont use generally but still useful to know how to code.

## Day 2: Red Nosed Reports

I wanted to use languages I haven't got much experience in for most of AoC so for this chanllange I decided to use Julia. I wrote over the code for part 1 since part 2 is essentially the same idea but with just one extra step.

## Day 3: Mull It Over

An interesting introduction to regular expressions within Julia. I found it useful for learning some of the Regex notation.

## Day 4: Cerers Search

This problem was another interesting one. I originally wanted to code an explicit search for the 'XMAS' in both parts similar to the use in Day 3 but eventually reverted back to a standard type of algorithm I have written a few times before in python.

## Day 5: Print Queue

Anotehr day where I changed the method of writing my solution part way through although not to necessarily speed up or improve the code. I have likely made it difficult to run since the input needs to be explicitly broken into two parts but that can be done with an external code rather simply. 

## Day 6: Guard Gallivant

I quite liked this one as it seemed fairly simple to use part 1 in part 2 with only a few minor changes. I did make an assumption on the amount of visits of squares creating an infinite loop.

## Day 7: Bridge Repair

I decided to go back to python for this problem. I found the solution simple in python and using a recursion loop that I probably don't use often enough so it was nice to gain extra experience with this.

## Day 8: Resonant Collinearity

A nice challenge, looking at distances between antenna pairs.

## Day 9: Disk Fragmenter

Using a dictionary to assign the length indicated but julia doesn't automatically order dictionaries so I needed a work around.

## Day 10: Hoof It

Created a Breadth First search to identfy a traversable path. I treated it like a word search taking code from my Day 1.
