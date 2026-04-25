number = 0
while number < 7 :
    number = number + 1
    print(number)
print("bye bye")


# to find fcttorial
i = 1
result = 1
if i == 0:
   result = 1
else:
    while (i <= 100):
        result = result * i
        i += 1
print(result)

# to find sum of number given by user
n = int(input("enter num:"))
sum = 0
i = 1
while (i <= n):
    sum = sum + i
    i = i + 1
print("the sum is ", sum)


##
list1 = ['playing', 'is', 'fun','manhil']
ctr = 0
while ctr < len(list1):
    print(list1[ctr])
    ctr +=1
print(list1)

###8 using iterables(pop)
list2 = ['learning', 'is', 'fun','kiran']
print(list2)
x =1 
while list2:
    print(x)
    x += 1
    list2.pop()
print("after pop",list2)

# to find fibonnanci
n = int( input("enter count:"))
i = 1
if n<1:
    fib = []
elif n==1:
    fib = [0]
elif n ==2:
    fib = [0, 1]  
elif n > 2:
    fib = [0, 1]  
    while (i < n-1):
        fib.append(fib[i] + fib[i-1])
        i += 1
print("Fibonacci: ", fib)

# implemention of nested loops
# this parent to child mapping
a = [5,6,7,8]
while (a):
    print("outer:",a.pop())
    b = ['manahil', 'ahsan']
    while (b):
        print('\t inner:', b.pop())
print(a)
print(b)

# break and continue
n = 0 
while  (True):
    n = n+1
    if(n == 5):
        break
    print(n)
print("outside loop" )

n = 10 
while n>0:
    n = n - 1
    if (n == 5 or n == 7):
        continue
    print(n)
##
n = 10
while n > 0:
    n = n-1
    print (n)
else:
    print("nothing")


## 
squares = ['orange', 'orange','purple','blue','orange']
new = []
while squares and squares[0] == 'orange':
    new.append(squares.pop(0))
print(new)
print(squares)

### iter
list3 = ['banana','apple','mango']
a = iter(list3)
print(next(a))
print(next(a))
print(next(a))

for i in list3:
    print(i)
print(list3)


friends = ('manahil','ahsan','orhan')
for i in friends:
    b = friends.count('i')
    print(b)

word = "i am having fun"
count = 0
for characters in word:
    if characters == 'i':
        count = count+1
print(count)

d1 ={
    'Name':'manahil',
    'Gender': 'female',
    'Age': 20,
    'Height': 5.2,
    'Occupation': 'student'
}
print("iterating through")
for i in d1:
    print(i)

for i in d1.keys():
    print(i)

for i in d1.values():
    print(i)

for i in d1.items():
    print(i)

#### 
num = int(input("enter num fro table:"))
for i in range(1,11):
    result = num * i
    print("{} * {} = {}".format(num, i , num*i))
##

u = int(input("enter num for triangle:"))
for i in range(1, n+1):
    print(' ' * (n - i) + '*' * i)


import turtle
t = turtle.Turtle()
for n in range(4):
    n = t.forward(100)
    n = t.right(90)
    
turtle.done()

