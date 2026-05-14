try:
 firstfile = open('myfile.txt', 'r')
 secondfile = open('second.txt', 'a')
 for line in firstfile:
  secondfile.write(line)
except FileNotFoundError as e:
    print("Exception found...:",e)
finally:
    firstfile.close()
    secondfile.close()