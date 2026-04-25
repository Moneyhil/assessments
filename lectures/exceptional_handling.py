# if i write ) in print this will give syntax error
a = 1
print(a)

#exception is aur program is syntatically rigth
# if you write 8 or 4 this will give index out of range
mylist = [2,33,5]
print(mylist[0])

try:
    far = float(input("entaer F temp:"))
    cel = (far - 32.0)* 5.0/9.0
    print(cel)
except:
    print("error")
print("gr8 going")

try:
    (1/0)
except:
    print("error will occured")
print("keep going")

try:
    #a = z 
    z = 45/0
    print(z)
    a = 34 +'hello'
except Exception as e:
    print("exception")

try:
    b = 34 + 'hello'
except TypeError:
    print("typeError")
else:
    print("this is else block")

try:
    list1 = [1,3,4]
    print("list elements are:",list1)

except ZeroDivisionError:
    print("zero exception")
except NameError:
    print("nameError")
except TypeError:
    print("TypeError")
except IndexError:
    print("IndexError")
else:
    print("this is else block")
finally:
    print("finally will always execute")


#x = 'hello'
#if not type(x) is int:
    #raise TypeError("only integer are allowed")
#print("program continue as x is a number")

x = 'hello'
assert type(x) is int, "x should be integer"
print("program continue")

age = -1
assert age> 0
print("error")
