# Bugged Python Code

def add_numbers(a, b):
# Syntax Error
#def add_numbers(a, b):  FIX : adding missing colon

    sum = a + b
    print("The sum is: " + sum)
# Type Error
#   result = a + b      # FIX 5 (part 1): Renamed variable and plan to return it
#   return result      # FIX 5 (part 2): Function now returns the sum instead of printing directly


numbers = [10, 20, 30]

# Index Error
# FIX : range changed from (0,4) to (0,3) OR simply use len(numbers)
#for i in range(len(numbers)):
for i in range(0, 4):
    print("Number: ", numbers[i])

result = add_numbers(5, 5)
print("Result =", result )




