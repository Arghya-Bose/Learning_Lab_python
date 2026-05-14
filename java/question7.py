def solve(n, array):
    array.sort()
    
    if n % 2 == 0:
        print((array[n//2] + array[n//2 - 1]) / 2)
    else:
        print(array[n//2])

# Testcases (you can provide the input here as an example)
arr = [1,2,3,4,5,6]
solve(len(arr), arr)
