#random integer between 1 and 10
import random

random_integer = random.randint(1, 10)
print(random_integer)

#random float between 0 and 1
import random

random_float = random.random()
print(random_float)

#Random float between 0 and 5
import random

random_float = random.random() * 5
print(random_float)

#Coin toss simulation
import random

coin = random.randint(0, 1)

if coin == 1:
    print("Heads")
else:
    print("Tails")

#list operations
fruits = ["Apple", "Banana", "Mango"]

print(fruits[0])   # Apple
print(fruits[-1])  # Mango (negative index)

#Modify list item
fruits = ["Apple", "Banana", "Mango"]

fruits[1] = "Orange"
print(fruits)

#Add item to list
fruits = ["Apple", "Banana"]

fruits.append("Grapes")
print(fruits)

#Extend list with another list
fruits = ["Apple", "Banana"]
tropical = ["Mango", "Pineapple"]

fruits.extend(tropical)
print(fruits)


#Choose a random person to buy lunch
import random

names_string = input("Enter names separated by a comma and space: ")
names = names_string.split(", ")

random_index = random.randint(0, len(names) - 1)
person = names[random_index]

print(person + " is going to buy the meal today!")

#Treasure map
line1 = ["⬜","⬜","⬜"]
line2 = ["⬜","⬜","⬜"]
line3 = ["⬜","⬜","⬜"]
map = [line1, line2, line3]

print(f"{line1}\n{line2}\n{line3}")

position = input("Where do you want to put the treasure? ")

column = int(position[0]) - 1
row = int(position[1]) - 1