# cant change tuple also
# allows duplicate elements
# iterateable
# used () for tuple

t1 = (1,2,3,4,5)
print("t1:",type(t1))

t2 = (2.3,5.6,1.8)
print("t2:",t2)

t3 = ('hello','this','F','good show')
print("t3:",type(t3))

t4 = (True,False)
print("t4:",type(t4))

#### this gives tuple
t5 = (25,)
print("t5:",type(t5))

t6 = 25 , 56
print(type(t6))

a,b,c,d = 1,2,3,4
x = a,b,c,d
print(type(x))

t7 = ("kiran", 30, 5.5, (10,'Khursheed'))
print(type(t7))

t8 = (1, "Hello", [8, 'OK', 6],(1,2,'BYE'),5.5)
t8[2][1]= 'not ok'
print(t8)

# tuple cant get change but the list in the tuple can

#### packing 
a = ('manahil','wajiha','kiran')
print(a)
print(type(a))
x, y, z = a
print(x,y,z) # tjis is unpacking
print(type(a))

#### assesing elements in tuple

print(a[0][2])
t7 = ("kiran", 30, 5.5, (10,'Khursheed'))
print(t7[3][1][7])
print(t7[-4])
print(t7.index(5.5))
print(t8.index('Hello'))

t9 = (1,2,3,5,6,7)
print(t9[::-1])
print(t9[::-2])
print(t9[:4:-2])
print(t9[4::-2])

# concatination
g = a + (7,9)
print(g)
m = 1,2,3
c = (0,) + m
print(c)

k = 1,2,3
l = (k) * 3
print(l)

deli = "#"
str = deli.join(a)
print(str)

### max , min , sum , len

print(len(t9))
print(max(t9))
print(min(t9))
print(sum(t9))

tt = (3,8,1,6,0,8,4)
list1 = sorted(tt)
list2 = sorted(tt, reverse=True)
print(list1)
print(list2)

list3 = sorted(a, key=len)
print(list3)