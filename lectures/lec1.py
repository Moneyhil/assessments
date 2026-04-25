#name = input('what is your name?')
#print(name)

# "type function can use to find type of any variable
# to see value use "print"

#to print type and list
#nameinstructor = "kiran"
#nameinstructor
#type(nameinstructor)

#no_of_lectures = [77, 89]
#print (no_of_lectures)
#print(type(no_of_lectures))

#name = "kiran"
#name 
#type(name)

#no = ["mad", "jhjg"]
#print(no)
#print (type(no))

#can define and print multiple variables in same line
#a, b, c = 55, 99, "manahil"
#print(a, ":",b,":",c)

#print (a,b,c ,sep=":")
#sep is used to seprate

#how to check id
#if value is diffrent then the id will be different 
x = 92
y = 92
#print (id(x),id(y))

#del any id
# garbage collecter del the orphand id for example 
del y
#print (dir())

#print (id(y))

#print(dir())



#DATA TYPES IN PYTHON  
#IMMUTABLE cannot chnage like numeric,string,tuple
#MUTABLE cna change the value like list, dictionery,set

name =" manahil"
#print(id(name))
name = "manahil saeed" 
#print(id(name))

#now for list 
name1 = [10,1]
#print(id(name1))

name1[0] = "mana"
#print(id(name1))

#numeric data types
#> greter than is comparison operators

#issue with float data
a = 3.30
b = 1.10 + 2.20

c = (a == b)
a,b,c
#print(c)

#type casting
#IMPLICIT

#a = 4//2
#b = 4//0.2
#print (type(a), type(b))
#print (a,b)

#EXPLICIT
a = '21'
type(a), a

b = float(a)
#print(type(b), b)
#print(id(a),id(b))


#convert integer into string using str(a)
num =34
print(type(num),num)

mystr = str(num)
print(type(mystr), mystr)

#ARITHMETIC OPERATORS
#x=4
#print(x)
#x += 5
#print(x)

#comparison operator
x= 9
y= 8
print('x==y is',x==y)
print('x>y is',x>y)
print('x!=y is',x!=y)
print('x<=y is',x<=y)

#logical operator
x =True
y = False
print("x or y",x or y)
print("x and y",x and y)

numb = 3
print((2>3 and 4<=5)or not (numb < 0 and True))


#short circuit when divide by zero
#apply guarde condition
x = 8
y = 0
#z = ((x<=6 and (x/y))
z = ((x<=6) and (y!=0) and (x/y))
print(z)


#BITWISE OPERATORS
x = 10
y = 4
print('x & y', x&y)
print('x | y', x|y)
print(' ~ y', ~y)


print(id(x))
print(id(y))
print(id(z))

print(dir(x))


vd = ['name']
vx = ['name']

print(id(vd))
print(id(vx))
