fd = open("f1.txt","rt")
print(fd)
# this will read only firstt five characters in the file
rv = fd.read(5)
print(rv, type(rv))
# you must call the open function again
fd = open("f1.txt","rt")
#when you give nothing in paranthesis this will read the whole program
rv = fd.read()
print(rv)
#try to read again there will be nothing asss evrything is already is readed
f= fd.read()
print(f)
# you must close the file
fd.close()

# this will print the lines
fd = open("f1.txt","r")
print(fd.readline())
print(fd.readline())
print(fd.readline(6))

fd.close()


fd = open("f1.txt","r")
print(fd.readlines())
fd.close()

fd = open("f1.txt","r")
print(fd.readlines(10))
fd.close()


fd1 = open("out.txt","w")
rv= fd1.write('Pytthon is awesome')
print("numbers of bytes written in files:",rv)
fd1.close()

fd2 = open('out1.txt','w+')
print("existing data in the file:",fd2.read())
fd2.write('learning in python')
print("data in out1.txt after writing:",fd2.read())

fd2.seek(0)

print(fd2.read())

fd2.close()

fruits = ["\nApple","\nBanana","\nOranges"]

# open file in append mode so i can add new data in tha file not removing the ol
fd3 = open("out.txt",mode ="a")

for fruit in fruits:
    fd3.write(fruit)

fd3 = open("out.txt","r")
print(fd3.read())

fd3.close()


## using with sttatemnt
with open("f1.txt",'r') as fd:
    print(fd.read())


with open("out.txt",'r') as fd4:
    for line in fd4:
        print(line)

totalwords = 0
with open("f1.txt","r") as fd5:
    for line in fd5:
        listoftokens = line.split(' ')
        print(line, len(listoftokens))
        totalwords = totalwords + len(listoftokens)
print("\ntotal words in this file:",totalwords)
  

import os

status = os.stat("out.txt")

print("file size:",status.st_size)


## csv
import csv
with open('manahil.csv','r') as fd :
    obj = csv.reader(fd)
print(obj)

with open('manahil.csv', 'r') as fd:
    obj = csv.reader(fd)
    for line in obj:
        print(line)

fd = open('DROP.jpg','rb')
print(fd)
fd.close()

from PIL import Image
img = Image.open("DROP.jpg")
print(img.format)
print(img.size)

#img.show()

import numpy as np
img_array = np.array(img)
#print(img_array.shape)
#print(img_array)

#print(img)


img1 = Image.open(r'C:\Users\DELL\Pictures\welcomscreen.jpg')
#print(img1)
#img1.show()



width, hieght = img.size
left_half_box = (0,0, width//2, hieght)
img_cropped = img.crop(left_half_box)
print(img_cropped)

img_cropped.save('DROP1.jpg')


def search(fname):
    ctr = 0
    word_search = input("enter the word you want to search:")
    fd = open(fname,"r")
    for line in fd:
        words = line.split()
        for word in words:
            if (word == word_search):
              ctr += 1
    fd.close()
    return ctr
rv = search('f1.txt')
print("Word found",rv,"time in the file") 