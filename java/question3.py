def function123(n, arr, UNQ):
    count = 0
    for num in arr:
        if num < UNQ:
            count += 1
    if count % 2 == UNQ % 2:
        print("WOW")
    else:
        print("OKAY")

# Example usage
arr = [1, 2, 3, 4, 4, 100]
UNQ = 5
function123(len(arr), arr, UNQ)
