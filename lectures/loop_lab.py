# Write your code 
for i in range(-4,5):
    print(i)

# Write your code
g = ['rock','R&B','Soundtrack','R&B','soul','pop']
for genres in g:
    print(genres)

# Write your code 
s = ['red','yellow','green','purple','blue']
for square in s:
    print(square)

# Write your code 
playlistratings = [10, 9.5, 10, 8, 7.5, 8, 10, 10]
i= 0
rating = playlistratings[0]
while(i < len(playlistratings) and rating >=6):
    i = i +1
    print(rating)


### codde to create new list only having oranges
squares = ['orange', 'orange', 'purple', 'blue ', 'orange']
new_squares = []
i = 0 
while(i <len(squares) and squares[i] == 'orange'):
    new_squares.append(squares[i])
    i = i + 1
print(new_squares)


# Write your code for 6 & 7 table using for loop
print('mul of 6:', )
for i in range (10):
    print("6 * ",i,"=",6*i)
print('mul of 7:')
for i in range(10):
    print("7 * ",i,"=",6*1)



# Write your code to find 7 letter animal name
animal = ["lion","giraffe","gorilla","parrots","crocodile","deer","swan"]
new = []
i = 0
while i<len(animal):
    g= animal[i]
    if (len(g)==7):
        new.append(g)
    i = i +1
print(new)