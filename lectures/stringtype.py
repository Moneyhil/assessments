#len is a functiion
# function could be built in and custom 




# str.lower or str.upper  use to store data in lower case

str1 = "manahil saEeD is a StuDent FRom eXD"
print(str1)
 
r= len(str1)
print(r)

r= str1.lower()
print("lower=", r)

r= str1.upper()
print("upper=",r)

r= str1.capitalize()
print("capital=",r)



# str.strip() method is used to remove spaces
# lstrip used to remove sapce from left & rstrip is used to remove from rigth 

str2= "      enjoying my day      "

t= str2.strip()
print(str2)
print("from both side=",t)

t= str2.lstrip()
print("from left=",t)

t= str2.rstrip()
print("from right=",t)


# f and {} can be used for formatting any thing like
print(f'{str2} in exd academy by nvtac')


# str.startswith() method

str3= "learning is fun with exd academy"
print(str3.startswith('learning'))

print(str3.startswith('no'))

print(str3.startswith("is",10))

#it is case sensitive
print(str3.startswith('Learning'))

# str.split() is used to add elements in string 
# split return type is list

y=str3.split()
print(y)

print(type(str3))
print(type(y))

# sep is used to sep adding na subtracting
str4="my name is manahil"
u=str4.split(sep='i')
print(u)

# str.join
# join string type is list

print('#'.join(y))

delimeter="&"
print(delimeter.join(y))

p="%".join(u)
print(p)
print(type(p))

# str.find() method is used to find character

str5="lSearningadvancePythonProgrammingS"

print(str5.find('advance'))

print(str5.find('P', 9))

print(str5.find('a',0, 9))

# str.replace used to rrpalce any wordsP
print(str5.replace('S',''))

newstring= str5.replace('Programming','developing')

print(newstring)


# str.formatting by using f

#comparison operator
#is used for memory address
#== used for 
# in used for membership is it part of variablle







