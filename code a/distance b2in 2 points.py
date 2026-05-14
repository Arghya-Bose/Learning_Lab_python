print("Enter coordinates for point 1: ")
x1 = int(input("x1 = "))
y1 = int(input("y1 = "))
print("Enter coordinates for point 2: ")

x2 = int(input("x2 = "))
y2 = int(input("y2 = "))
distance = (((x2 - x1)**2) + ((y2 - y1)**2))**0.5

print("The distance between the two points is", distance)

