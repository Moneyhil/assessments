s1 = {1,2,3,4,5}
print(s1, type(s1))

s2 = set ([1,2,4,3,5])
print(s1, type(s1))

str = set(" 2.3, manahil")
print(str, type(str))


## empty set

s3 = set ()
print(s3,type(s3))

s4 = {True,False,True,False,0,1,0}
print(s4)
# if we rigth same value set will show output only one ttime
s5 = {"kiran","kiran", 303, 5.5}
print(s5,type(s5))


# memory address will be diffrent
a= {1,2}
b= {1,2}
print(a is b)

## sets cant have indexing

## you cannot have list ,set ,dictionery in set
#s6  = {"kiran", 30,[10]}


# in sets case u cant have nested sets
#s6 = {"kiran", 10,{9393}}
#print(s6, type(s6))
# unpaking in sets
s6  = set(['learning','is','fun'])
print(s6)

x,y,z = s6
print(x,y,z)

# packing in sets
t92 = x,y,z
set2 = set(t92)
print(t92)


## example2 pack
s7 = set(['manahil','saeed'])
a,b = s7
print(a,b)
s8 = a,b
set3 = set(s8)
print(s8)

## how we can aceess differnet elementt of sets
#sets are unordered list

myset = set([1,'learning','at','exd','is','fun',22])
for i in myset:
    print(i)
    print(type(myset))
    # membership oeprator
g= 'at' in myset
print(g)

myset.add(283982134635)
print(myset)
gh = set()
gh.add(25)
gh.add(32)
print(gh)

####
gh.update(['manahil',888,999])
print(gh)
####
gh.pop()
print(gh)
####
gh.remove(888)
print(gh)
####
gh.discard('manahil')
print(gh)
####
gh.clear()
print(gh)
####
del gh


##TYPE CASTING

str2 = "manahil is a very sweet girl"
s2 = set(str2)
print(s2)


set5 = set(str2.split(' '))
print(set5)
print(type(set5))

set6 = "#".join(str2)
print(set6)

set9 = {1,2,3,4,5,6,7,8,11111111}
print("minimum:",min(set9))
print("maximum:",max(set9))
print("lenght:",len(set9))
print("sum:",sum(set9))
####
set10 = {1,5,7,46,445,63,9,8}
print(set9.union(set10))
####
print(set9|set10)
####
print(set9.intersection(set10))
print(set9&set10)
#### 
print(set9-set10)
print(set9.difference(set10))

## dono sets me k dafa a rahe ho

set01= {'kiran','khursheed'}
set02= {'aaraaiz','abdul ahad','kiran'}
set03 = set01 ^ set02
print(set03)
print(set01.symmetric_difference(set02))
#####
print(set01.issubset(set02))
print(set01 <= set02)

#####
print(set01.issuperset(set02))

####
print(set01.isdisjoint(set02))

