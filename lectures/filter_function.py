numbers = [1,4,3,5,6,9,7]
result = filter(lambda x :x%2 == 0 ,numbers)
print("even numbers:",list(result))

numbers = [1,4,3,-5,6,9,7]
result = filter(lambda x :x<0,numbers)
print(list(result))
