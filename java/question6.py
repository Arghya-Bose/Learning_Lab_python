import sys

def function123(L, R, n):
    # Calculate the sum from L to R using the sum formula
    sum=0
    for i in range(L,R+1):
        sum +=i
    print (sum)

    # Compare the sum with n and print the result
    if sum == n:
        print("neutral")
    elif sum > n:
        print(f"decrease {sum - n}")
    else:
        print(f"add {n - sum}")

# Testcases are sent as command line arguments

L = 5
R = 7
n = 18
function123(L, R, n)
