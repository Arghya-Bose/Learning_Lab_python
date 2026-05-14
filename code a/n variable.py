n = int(input("Enter number of values : "))
list1 = []

for i in range(0, n, 1):
 x = int(input("Enter integer: "))
 list1.append(x)

for i in range(0, n, 1):
 x = list1.pop(0)
 list1.append(x)
 print(list1)
