import argparse
from math import isqrt

# I have not used classes yet, I feel like yesterday may have been a good place to use classes but hey ho. (Or Ho Ho as it's Christmas)
# Is this built for Julia? Starting at n=1

class PasswordClass:
    def __init__(self, seed):
        """
        Starts puzzle for origin seed and at n=0
        """
        self.seed = seed

    def length_after(self, n):
        """
        Return length of the current string
        """
        return len(self.seed) + n * (n+1) // 2

    def length_letter(self, position):
        """
        Return current position by using the algorithm to calculate what the letter is
        """
        while position > len(self.seed):
            n = isqrt(2 * (position - len(self.seed)))
            while self.length_after(n) < position:
                n += 1
            while self.length_after(n-1) >= position:
                n -= 1

            j = position - self.length_after(n-1)
            position = 2 * n - j
            #print(position)
        return self.seed[position - 1]


    def step(self):
        """
        Run a step of the algorithm and added characters, in reverse order
        """

        self.n += 1
        chunk = self.string[self.n - 1 : 2 * self.n - 1]
        self.string += chunk[::-1]

    def password(self, start, length):
        """
        Loop until password length is acheived and returns password.
        Changed so looping is now in a different function that can handle memory allocation
        """

        return "".join(self.length_letter(p) for p in range(start, start + length))

def reading(password_prompt):
    """
    Reads the password promot
    """

    values = {}
    with open(password_prompt) as file:
        for line in file:
            if ":" in line:
                key, value = line.split(":",1)
                values[key.strip().lower()] = value.strip()
    return values["seed"], int(values["password start"]), int(values["password length"])

def main():
    """
    This is where the magic happens. This is python-callable
    """
        
    PasswordPrompt = argparse.ArgumentParser(description="The clues for finding the password")
    PasswordPrompt.add_argument("file", help="This should be a plain text file containing the password prompt")
    args = PasswordPrompt.parse_args()

    seed, start, length = reading(args.file)
    start_pt2 = start+100000000000000
    sp = PasswordClass(seed)
    print("Password (pt 1 solution):", sp.password(start,length))
    print("Password (pt 2 solution):", sp.password(start_pt2,length))

if __name__ == "__main__":
    main()