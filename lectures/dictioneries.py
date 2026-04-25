students= ['aqsa','sana','wajeeha','kiran','basirat','hrm']
marks= [81,52,70,74,78,84]
i = students.index('wajeeha')
print("\n")
print(marks[i])


dict1 = {'aqsa':81,'sana':52,'wajeeha':70,'kiran':74,'basirat':78,'hrm':84}

print(dict1)
print(type(dict1))
print(id(dict1))

dict2 = {
    2580:'var1',
    2582:'var2',
    2586:'var3'
}
print(dict2)

dict3 = {
    'name':'kakamama',
    1:10,
    'abc':25,
    33: 'xyz'
}
print(dict3)

dict4 = {
    1:'manahil',
    2:'manahil'
}
print(dict4)

dict5 = {}
print(dict5)

dict6 = dict([('name','khursheed'),('age', 75)])
print(dict6)
# if you add key as list it will give error
#dict keys can only have immutable values
# not mutable values like list and setts
dict7 = {
    'name':'kaka',
    43 : (2,4,6)
}
print(dict7)

dict8 = {
    'name': 'manahil',
    'occupation':'developer',
    'address':{
        'house': 3, 'area': "bhikhi road", 'city':'shiekhupura'
    },
    "phone":'0300-0000000'
}
print(dict8)

## when you craete new dic its id will be different 

print(dict8.get('occupation1'))

print(dict8.get('address').get('city').upper())
print(dict8['address']['city'].upper())

dict9 = {
    'name':"manahil",
    'age': 22,
    'address': "shiekhupura",
    'marks': [2,34,4]
}
print(dict9.items())
print(dict9.keys())
print(dict9.values())
# to change the value of specific value
dict9['name'] = 'wajiha'
print(dict9)
# to update like add new key and value into the dictioneries
dict9['key1'] = 'value1'
print(dict9)
dict9[22] = 'manahil'
print(dict9) 

dict9.update({'name':'kiran'})
print(dict9)
dict9.update({'key2':'value2'})
print(dict9)
# this is also used to merge two dictioneris
dict1.update(dict2)
print(dict1)

del dict9['age']
print(dict9)

dict10 = {'name': 'man',
          'age': 22,
          'address': 'skp'}
dict10.popitem()
print(dict10)

print(dict10.pop('age'))
print(dict10)

dict10.clear()
print(dict10)



dict1 = {'aqsa':81,'sana':52,'wajeeha':70,'kiran':74,'basirat':78,'hrm':84}
t1 = tuple(dict1.keys())
print(t1)


l1 = list(dict1.keys())
print(l1)

print(sorted(dict1, reverse=True))

print(sorted(dict1.keys()))

print(sorted(dict1.values()))

print(sorted(dict1.items()))


dict1 = {'aqsa':81,'sana':52,'wajeeha':70,'kiran':74,'basirat':78,'hrm':84}
def fun1(items):
    return items[1]
list1 = sorted(dict1.items(), key = fun1, reverse=True)
print(list1)

dict9 = {
    'name':"manahil",
    'age': 22,
    'address': "shiekhupura",
    'marks': [2,34,4]
}
def string(items):
    return items[1]

str1 = sorted(dict9, key = len)
print(str1)

list2 =['aaa','kiran','fiaqa','manahil']

print(sorted(list2,key=len))
def last_chara(list2):
    return list2[-1]
print(sorted(list2,key=last_chara))

def second_last(list2):
    return list2[-2]
print(sorted(list2,key=second_last))

def case(list2):
    return list2[0]
print(sorted(list2,key=case))

list3 = [10,22,34,-7]
print(sorted(list3, key=abs))

print(sorted(list3, key=str))

def reminder(list3):
    return [list3 % 3]
print(sorted(list3, key=reminder))

def by_a(list2):
    return list2.lower().count('a')  
print(sorted(list2, key=by_a , reverse=True))

list4 = ['manahil','occupation','ah','mhs', 'system', 'zainab']
set1 = set(list4)
print(set1)
print(sorted(list4, key=len))