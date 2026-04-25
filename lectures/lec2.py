#task1
a=15
b=27

a= a+b
b= a-b
a= a-b

print ('a=', a, 'b=',a)

#task2
x= 25
y = 25.0
x is y 
print(x==y)

#task3
price= 1200
discount=15/100
GST= 18/100


after_discount = price - (price * discount)

final_price = after_discount + (after_discount * GST)
print("Price after Discount:", after_discount)
print("Final Price after GST:", final_price)
print()


#task 4

a= 12
b= 25 
c= 181

middle = (a + b + c) - a - b
#middle= (a*((b <=a<-c)or (c<=cd)))
print('middle number',middle)

#task 5
num= 4782

thousand = num //1000
print("num//100", num //100)
hundreds = (num // 100) %10
print

thousand = 4782-782
hundreds = 4782-4082
tens = 4782-4702
ones = 4782-4780


print(thousand)
print(hundreds)
print(tens)
print(ones)

#task 6

x=2
y=5

#n=int(input("enter any number =" ))

#print( n%2==0, n%5==0)

print(type(num))













#strings are immutable


str1= 'manahilsaeed'
print(id(str1))

str1= 'manasaeed'
print(id(str1))
print(str1)


#SLICING
#satrting index wil include not ending

str2= 'learningadvancepythonprogramming'
print(str2[0:4])
print(str2[:10])
#if we start from left it is zer0
#but if we start from reigth it will be -1

print(str2[11:16])#from start till before th e4th index
print(str2[19:])
print("str2[19:len(str2)]:",str2[19:len(str1)])
print(str2[5:2])# this will give empty result



#SLICING WITH A STEP [string:end:step]

print(str2[::])
print(str2[::1])
print(str2[::2])#a step of 2
print(str2[:10:1])
print(str2[::3])

#REVERSE SLICING 
str3= "0123456789"

print(len(str3))
print(str3[len(str3):0:-1])

print(str3[10:4:-1])


#STRING CONCATINATION
#CREATING LARGE STRING

str4= 'hello '
print(str4 * 3)

print(len(str4))