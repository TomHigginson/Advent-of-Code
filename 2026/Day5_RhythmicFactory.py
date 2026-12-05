import argparse
import re # REGEX yay

TOKEN = re.compile(r"\[([^\]]*)\]")
NUMBER = re.compile(r"^-?\d+$")
REPLACE = re.compile(r"^(\d+)\s*->\s*(\d+)$")

def split_sign(value: int):
    """
    Digit operations ignore minus signs
    """
    return (-1 if value < 0 else 1),str(abs(value))

def join_sign(sign:int, digits:str) -> int:
    """
    Rebuilt from the sign and digits
    """
    return sign * int(digits) if digits else 0

def enter_number(display: int, digits: str) -> int:
    """
    Doed the [A] operation
    """

    if display == 0:
        return int(digits)
    if digits.startswith("-"):
        raise ValueError(f"cannot append a negative number ({digits}) to {display}")
    sign, current = split_sign(display)
    return join_sign(sign, current + digits)

def multiply(display: int, n: int) -> int:
    """
    Does the [*A] operation
    """
    return display * n

def divide(display: int, n:int) -> int:
    """
    Does the [/A] operation
    """
    if n == 0:
        raise ZeroDivisionError("cannot divide by 0")
    return display // n

def replace_digits(display: int, old:str, new:str) -> int:
    """
    Does the [A -> B] opseration
    """
    sign, digits = split_sign(display)
    return join_sign(sign,digits.replace(old, new))

def octal(display:int) -> int:
    """
    Does the [oct] operation
    """

    sign, _ = split_sign(display)
    return join_sign(sign, format(abs(display),"o"))

def backspace(display: int) -> int:
    """
    Does the [bksp] operation
    """
    sign, digits = split_sign(display)
    return join_sign(sign, digits[:-1])

def applying_dial(display: int, dial:str) -> int:
    """
    Apply a single function from a single dial
    """

    command = dial.strip()
    low = command.lower()

    if low == "oct":
        return octal(display)
    if low == "bksp":
        return backspace(display)

    m = REPLACE.match(command)
    if m:
        return replace_digits(display, m.group(1),m.group(2))

    if command.startswith("*") and NUMBER.match(command[1:].strip()):
        return multiply(display, int(command[1:]))
    if command.startswith("/") and NUMBER.match(command[1:].strip()):
        return divide(display, int(command[1:]))

    if NUMBER.match(command):
        return enter_number(display,command)

    raise ValueError(f"unrecognised command: [{command}]")

def main():
    """
    This is where the magic happens. This is python-callable
    """
    
    dials = argparse.ArgumentParser(description="The possible dial for the microwave")
    dials.add_argument("file", help="This should be a plain text file containing the dials available")
    args = dials.parse_args()

    with open(args.file, "r") as file:
        buttons = list(dict.fromkeys(b.strip() for b in TOKEN.findall(file.read())))
    # print("Buttons:", " ".join(f"[{b}]" for b in buttons))

    START = 0

    for max_presses, max_digits in [(3, None), (None, 4)]:
        found = {}                      
        frontier, seen = {START: []}, {START}
        presses = 0
        while frontier and (max_presses is None or presses < max_presses):
            presses += 1
            nxt = {}
            for value, path in frontier.items():
                for b in buttons:
                    try:
                        new = applying_dial(value, b)
                    except (ValueError, ZeroDivisionError):
                        continue        
                    if max_digits and len(str(abs(new))) > max_digits:
                        continue
                    found.setdefault(new, path + [b])
                    if new not in seen:
                        seen.add(new)
                        nxt[new] = path + [b]
            frontier = nxt

        # if max_presses:
        #     print(f"\nUp to {max_presses} presses: {len(found)} reachable numbers:")
        #     for n in sorted(found):
        #         print(f"{n:>12}  ({len(found[n])} presses)  " + " ".join(f"[{b}]" for b in found[n]))
        # else:
            # print(f"\nAny number of presses, results up to {max_digits} digits: "
            #       f"{len(found)} reachable numbers")
        if max_presses == 3:
            print(f"Sum of 3-button reachable numbers (Part 1 Solution): {sum(found)}")
        else:
            print(f"Sum of all reachable numbers (Part 2 Solution): {sum(found)}")
            
    
    
if __name__ == "__main__":
    main()


    