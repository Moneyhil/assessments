from functools import reduce
def myadd(a,b):
    return a+b

num = [47,11,42,13]
rv = reduce(myadd,num)
print(rv)

rv = reduce(lambda x,y : x+y, num)
print(rv)

num1= [1,2,3,4,5]
rv = reduce(lambda x,y : x*y, num1)
print(rv)


num2= [-10,-20,-93,-4,-5]
rv = reduce(lambda x,y:x if x>y else y, num2)
print(rv)


def last(s):
    return s[-1]
t1 = ('abcz','xyza','bas','kiran')
rv = sorted(t1,key= lambda s : s[-1]  )
print(rv)
print("original tuple,",t1)

mylist = [(4,30),(6,15),(1,25),(9,8)]

rv = sorted(mylist,key= lambda s : s[0]  )
print(rv)

### lazy evaluation 
x= [1,2,3]
y =[4,5,6]

zip_object = zip(x,y)

mylist = list(zip_object)
print(mylist)

