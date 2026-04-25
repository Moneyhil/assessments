list1= [1,2,3,4,5]  
print(list1)

list2= [3.7,6.5,3.8,7.95]
print(list2)

list3= ["hello", "this", "F","good show"]
print(list3)

list4= [True,False,True]
print(list4)

list5= [] 
print(list5)

print(type(list5))

list6= ["kiran" , 90 ,5.5,[10,'khurshed']]
print(list6)

empty_list=[]
print(list1,list2, empty_list, sep='\n')


x=[1,2,3]
y=[1,2,3]
print(id(x),id(y))
r=x is y
y=x==y
print(r,y)


a=[1,2,3]
b=[3,2,1]
print(id(a),id(b),a is b, a==b)

#update from list
print(id(list1))
list1[2] = 55
print(list1)
print(id(list1))

#list acn duplicate elements

#  UNPACKING  
a,b,c,d=list3
print(a,b,c,d)

tuple1=a,b,c,d
list1=list(tuple1)
print(list1)
print(b)
print(type(b))


print(len(list4))

print(list4[len(list4)-1])

list9=["manahil","saeed","laiba","zainab"]
print(list9[0][3])
print(list9[3][5])

print(list6[3][1][3])

list6= ["kiran" , 90 ,5.5,[10,'khurshed']]
print(list6[-1])

print(list9.index("laiba"))

print(list6[3].index('khurshed'))


# SLICING

print(list6[-1][0])

############################
sweets= ["barfi","lado","ras malai","gulaab jamun","jalebi"]
print(sweets[0:3])
#########
feast= ["biryani","roti","korma","haleem","dessert"]
a,b,c,d,e= feast
print(e,d,c,b,a)

########
gifts=['perfume','chocolate','toys','money','dates','books']
print(gifts[::2])



#list concatination ////////////////////
#for adding two list aor to concatenate
random = gifts + feast
print(random)
#example 2
a = [1,2,3]
b = a + [4,5]
print(b)

#list Replicating //////////////////\
#to replicate any list by using *
a = random * 2
print(a)


#modifying / adding in list using operator[]
mylist = ['data science', 'development','learning','machine']
mylist[0:3]=['english','urdu']
print(mylist)
mylist[3:4]=['1']
print(mylist)

#list.append(value)
#to enter element at the end of list

mylist.append(1234)
print(mylist)

#list.extend() to enter any lists like conactenation
mylist.extend(gifts)
print(mylist)


#list.insert(index,value)
mylist.insert(4,'kiran')
print(mylist)

#list.pop
listx= ['1','33','44','5','6']
x = listx.pop(1)
print(x)
print(listx)

#remove methode
#y= listx.remove(44)
#print(y)

#listo = ['manahil','zainab','nimra']
#y = listo.remove(4)


#### TYPE CASTING
str = 'learning is fun'
print(type(str))
print("original string:",str,"and its type",type(str))

## len and max and min and sum
list_num = [3,8,1,6,0,8,4]
print("len", len(list_num))
print("min",min(list_num))
print("max",max(list_num))
print("sum",sum(list_num))
x= (list_num[3]*5)
list_num.insert(3,x)
print(list_num)