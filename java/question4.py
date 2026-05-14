import sys

def function123(n):
    print(f"{1-n} {n}")

# Input from command-line arguments
n = int(sys.argv[1])
function123(n)
