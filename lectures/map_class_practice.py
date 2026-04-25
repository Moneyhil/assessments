list4 = ('aqsa', 'kiran','nimra','aneesha')
result = map(lambda a:'DR.'+a,list4)
print(list(result))

name = ['  apple  ','   banana    ','    mango    ']
result = map(lambda a: a.strip().capitalize(),name)
print(list(result))


celcius = [12,33,55]
result = map(lambda a: (9/5)*a+32,celcius)
print("in farenhiet:",list(result))


list1= [1,2,3,4]
result = map(lambda a: f'Number: ,{a}',list1)
print(list(result))

list2 = [97,33,44,71]
result = map(lambda a: 'Distribute:' if a >75 else 'pass' if a>= 40 else 'fail',list2)
print(list(result))