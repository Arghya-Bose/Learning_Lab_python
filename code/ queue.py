import random
import time
import os

print("Introducing Love Calculator")
time.sleep(2)
print("\t\t\t ❤LOVE CALCULATER❤")
firstname = input("Enter your name:")
firstname.capitalize()

second_name = input("Enter your partner name:")
second_name.capitalize()

a = 60
b = 100
c = random.randint(a, b)

print("Loading......")
time.sleep(1)

print("Calculating............")
time.sleep(2)

print("❤",c,"%")

if(c>90):
    print("Happy Life")

else:
    print()
