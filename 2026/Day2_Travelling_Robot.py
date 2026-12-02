#import astropy
import argparse
#import numpy 

Colours = {
    "r": "red",
    "o": "orange",
    "y": "yellow",
    "g": "green",
    "b": "blue",
    "v": "violet",
}

order = list(Colours)
Position = {letter: i for i, letter in enumerate(order)}

def waypoint_name(waypoint):
    """
    Giving the name of the waypoint which may make it easier to
    add cool visulisations (or be a waste of code space) - who knows?
    """

    return [Colours[letter] for letter in waypoint]

def travel_distance(current,target):
    """
    Use iteratively, finding the distance travelled. 
    Does what it says on the tin really.
    """
    if Position[target] == Position[current]: # e.g. blue -> blue is +6
        return 6
    else:
        return (Position[target] - Position[current]) % len(order)

def total_travel(waypoints):
    """
    The magic, the main attraction, the useful one
    """

    distance = 0
    current = "r" # Only if robot always starts at red which is not clear

    for letter in waypoints:
        distance += travel_distance(current,letter)
        current = letter

    #distance = travel_distance(waypoints[0],waypoints[1])

    return distance

def rearrange_order(waypoints):
    """
    This is for part 2 - rearrange the waypoints so they are 'alphabetical'
    based on the reverse waypoints dictionary.
    """

    key = list(Colours)[::-1]
    order = key[-1:] + key[:-1]
    rank = {k:i for i, k in enumerate(order)}

    s = waypoints.strip().lower()
    return "".join(sorted(s, key=rank.get))

def main():
    """
    This is where the magic happens. This is python-callable
    """

    navigator = argparse.ArgumentParser(description="The robot input for waypoint navigation")
    navigator.add_argument("file", help="This should be the navigation plan")
    args = navigator.parse_args()

    try: 
        with open(args.file, "r") as file:
            instruct = file.read()
            waypoints = "".join(ch for ch in instruct.lower() if ch in Colours)

    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.")
        return

    #print(f"Waypoints: {waypoints}")
    #print(f"Colours:   {', '.join(waypoint_name(waypoints))}")
    print(f"The initial travel distance (Answer to Part 1):  {total_travel(waypoints)}")
    print(f"The maximum possible travel distance (Answer to part 2): {total_travel(rearrange_order(waypoints))}")

if __name__ == "__main__":
    main()