 para_area = b * h
 print("The area of parallelogram is %d." % para_area)
else:def area(name):
 name = name.lower()
if name == "rectangle":
 l = int(input("Enter rectangle's length: "))
 b = int(input("Enter rectangle's breadth: "))
 rect_area = l * b
 print("the area of rectangle is %d." % rect_area)
elif name == "square":
 s = int(input("Enter square's side length: "))
 sqt_area = s * s
 print("The area of square is %d." % sqt_area)
elif name == "triangle":
 h = int(input("Enter triangle's height length: "))
 b = int(input("Enter triangle's breadth length: "))
 tri_area = 0.5 * b * h
 print("The area of triangle is %d." % tri_area)
elif name == "circle":
 r = int(input("Enter circle's radius length: "))
 pi = 3.14
 circ_area = pi * r * r
 print("The area of circle is %d." % circ_area)
elif name == "parallelogram":
 b = int(input("Enter parallelogram's base length: "))
 h = int(input("Enter parallelogram's height length: "))

 print("Sorry! This shape is not available.")
 print("Calculate Shape Area")
 shape_name = input("Enter the name of shape whose area you want to
 find: ")
rea(shape_name)