# ALIASING  using = operator
# id remains the same

list1 = [1,2,3,4]
list2 = list1
print('ID old',id(list1))
print('ID new',id(list2))

list2[2]=9
print("old list",list1)
print("new list",list2)

#SHALLOW COPY
# diferent id
# also shallow copy only surface llevel no copy of nested list

list3 = list2[:]
print("old",list2)
print("new",list3)
print(id(list3))

# COPy
# also make changes in the id adress
import copy
list4 = copy.copy(list1)
print("id old", id(list1))
print("id new", id(list4))

old_list = [[1,2,3],[4,5,6],[7,8,9]]
new_list = copy.copy(old_list)

new_list[2][2] ='a'
print("old",old_list)
print("new",new_list)


## DEEP COPY

old_list = [[1,2,3],[4,5,6],[7,8,9]]
new_list = copy.deepcopy(old_list)

new_list[2][2] ='a'
print("old",old_list)
print("new",new_list)


#SORTING IN LIST

list_num = [3,8,1,6,0,8,4]
print(list_num)

list_num.sort()
print("acsending",list_num)

list_num.sort(reverse= True)
print("descending",list_num)

###
list_alp= ["XYZ","ABC","MNO"]

list_alp.sort()
print("acsending",list_alp)

list_alp.sort(reverse= True)
print("descending",list_alp)


#################
list8 = ['ccc','aaaaa','d','bb']
list8.sort(key=len, reverse=True)
print(list8)

#######
list9 = ['hvs','hsdj','shjf']
list9.sort(key=len)
print(list9)

def last(s):
    return s[-1]
list9.sort(key=last)
print(list9)


list_cric= ['shaheen','afridi','rauf','hasan','akhtar']
print(list_cric[0])
print(list_cric[4])


food_items = ['meetha', 'namkeen', 'barfi', 'jalebi', 'samosa']
food_items.append('icecream')
print(food_items)
food_items.insert(3, 'Burger')
print(food_items)
food_items.pop(1) 
print(food_items)

number=[2,4,6,8,10]
print("sum",sum(number))
print("min",min(number))
print("max",max(number))
