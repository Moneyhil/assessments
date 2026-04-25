square = lambda num:num**2
print(square(5))

def square2(num):
    return num**2
print(square2(5))

# lambda function of two for there sum
mysum = lambda a, b: a+b
rv = mysum(5.3,7)
print(rv)

mysum = lambda a, b,c: a+b+c
rv = mysum(5.3,7,9)
print(rv)

#
compare = lambda num1 : num1 % 2 == 0
print(compare(3))

def compare(num1):
    return num1 % 2 == 0
print(compare(3)) 

func = lambda s : s [2]
rv = func("Hello")
print(rv)

func1 = lambda s : s [::-1]
rv = func1("Hello")
print(rv)

func1 = lambda s : len(s)
rv = func1("Hello")
print(rv)

def myadd(a,b):
    return a+b
def mysub(a,b):
    return a-b
def mymul(a,b):
    return a*b

rv1= myadd(8,2)
rv2= mysub(8,2)
rv3= mymul(8,2)

print(rv1,rv2,rv3)


mysum= lambda a,b : a*b
print(mysum(6,2))

myadd= lambda a,b : a+b
print(myadd(6,2))

mymul= lambda a,b : a-b
print(mymul(6,2))


def myclac(op,a,b):
    return op(a,b)
rv1= myclac(lambda a,b:a+b ,8,2)
rv2= myclac(lambda a,b:a*b ,8,2)
rv3= myclac(lambda a,b:a-b ,8,2)
print(rv1,rv2,rv3)

greet = lambda name : f"hello,Dr.{name}!"
print(greet("Umer"))

mylist = [5,7,2,6,9]
def sqr(x):
    return x ** 2
map_object = map(sqr,mylist)
mylist_squared =list(map_object)

print("orig list:",mylist)
print("list with items squared:",mylist_squared)


mylist = [5,7,2,6,9]

map_object = map(lambda x :x**2,mylist)
mylist_squared =list(map_object)

print("orig list:",mylist)
print("list with items squared:",mylist_squared)

mylist1 = [4,8,3,2]
mylist2= [8,7,3,1]
result= map(lambda a,b :a/b,mylist1,mylist2)
print(list(result))


list3 = ('aqsa', 'kiran','nimra','aneesha')
result = map(lambda a: len(a),list3)
print(list(result))

list3 = ('aqsa', 'kiran','nimra','aneesha')
result = map(lambda a: a.upper(),list3)
print(list(result))

list4 = ('aqsa', 'kiran','nimra','aneesha')
#result = map(lambda a: a.append("Dr."),list4)
print(list(result))

celcius = float(input("enter temp:"))
result = map(lambda a: ((9/5)*a+32),list3)
print("in farenhiet:",result)