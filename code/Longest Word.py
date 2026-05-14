try:
 file = open('myfile.txt', 'r')
 words = file.read().split()
 max_len = len(max(words, key=len))
 for word in words:
 if len(word) == max_len:
 print("Longest word in the file: ", word)
except FileNotFoundError as e:
 print("Exception found...:",e)
finally:
 file.close()