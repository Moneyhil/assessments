import math
print(dir())

print(math.ceil(2.3))
print(math.factorial(10))
#####

import math as m

print(m.floor(2.4))


#in this you are only importing one function
from math import ceil
from math import ceil,floor
print

### this will import whole of the files
from math import *
print(dir())

#for pi value
print(pi)
#for TAU 
print(e)

# for infinity
print(math.inf)

print(math.nan)
print(type(math.nan))


### RANDOM 
import random

## this will givee btw [0,1] interql
rv= random.random()
print(rv)

#
rv= random.uniform(0,100)
print(rv)
##
rv= random.randint(0,100)
print(rv)
##
rv= random.randrange(0,5)
print(rv)

###
list1= ['kiran','khursheed','zaman']
print(random.choice(list1))


string= 'HappyLearning'
print(random.choice(string))



#### TIME MODULE

import time
print(dir())

## this will show current time
seconds = time.time()
dtg2 = time.ctime(seconds)
print(dtg2)

import calendar
## to see that year whole claneder
cy = calendar.calendar(2030)
print(cy)
## to see that specific month in any year
c = calendar.month(2021,11)
print(c)

print(calendar.isleap(2025))

#### OS library
import os
## to find which dir is in working
cwd = os.getcwd()
print(cwd)

mylist = os.listdir(os.getcwd())
print(mylist)

import datetime
timestamp = datetime.datetime.now().strftime("%Y-%m")
print(timestamp)

filename = 'testfile.txt'
print(filename.rsplit('.',1))

### THREADING

import threading
import time

def clean_room():
    print("clean room")
    time.sleep(2)
    print("room cleaned!")
def do_homework():
    print("doing homework")
    time.sleep(2)
    print("homework")
t1 = threading.Thread(target= clean_room)
t2 = threading.Thread(target= do_homework)
t1.start()
t2.start()
# this will wait until both finish
t1.join()
t2.join()
print("all task done")


### 
def color(pictures):
    print(f"color {pictures}...")
    time.sleep(2)
    print(f"Finished {pictures}!")

pictures = ["Sun", "Tree","House","Sky"]
threads = []

for pic in pictures:
    t = threading.Thread(target=color, args= (pic,))
    threads.append(t)
    t.start()
for t  in threads:
    t.join()
print("done")

import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import os
import urllib.request
os.makedirs("downloads1",exist_ok=True)


myurl = 'https://gist.githubusercontent.com/kiranzaman/79bac8e2ca947c7db5f25598ce85fc9d/raw/bf7c14aeaa68d644fda770896928bfa9b9b159e9/myfamily.csv'

urllib.request.urlretrieve(myurl,'downloads1/family.csv')
print("complete")