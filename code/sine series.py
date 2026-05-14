x = int(input("Enter the value of x: "))
n = int(input("Enter the value of n: "))
x = x * 3.1412/180
t = x
sum = x
for i in range(1, n+1):
 t = (t * pow((-1), (2 * i-1)) * x * x)/(2 * i * (2 * i+1))
 sum = sum + t
print("The value of sin(x) =", sum)