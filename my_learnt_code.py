 #foods i like Include:Chips,Kuku,Chapati,Nyama Choma,Anjera,
 #fruits i like;Banana,Grapes,Avocado,Mango,Orange,berries,Watermelons,Apple and Lemons
 #my goal i to say i like each of all these using loops not "print('i like.....')" one by one.

########################################################################
"""""
foods = ["Chips", "Kuku", "Chapati", "Choma", "Anjera"]
fruits = ['Banana', 'Grapes', 'Avocado', 'Mango', 'Orange', 'Berries', 'Watermelons', 'Apple', 'Lemons']

print('PART 1: Saying I like all foods and fruits using loops')
print('==================================================================')
for food in foods:
    print(f'i like {food}!')
    
print('----------------------------------------------------')
for fruit in fruits:
    print(f' i like {fruit}!')

#now you see!
# Foods and fruits I dislike
foods_disliked = ['Choma', 'Anjera']
fruits_disliked = ['Lemons', 'Berries']

print('PART 1: Saying I like all foods and fruits using loops')
print('==================================================================')
print('                                     ')
print('  ')
print(' ')
print('PART 2: what if i want to say i dont like some of these foods and fruits? how do i do that using loops?')
print('==================================================================')
# Foods
for food in foods:
    if food in foods_disliked:
        print(f"I don't like {food}!")
    else:
        print(f"I like {food}!")

print('----------------------------------------------------')

# Fruits
for fruit in fruits:
    if fruit in fruits_disliked:
        print(f"I don't like {fruit}!")
    else:
        print(f"I like {fruit}!")


# Now you see!
# Now what if I want to say I don't like some?
# Mistake I made was print('--------') inside loop instead of outside loop

print(' ')
# CONTINUOUS LOOP
print('PART 3: CONTINUOUS LOOP')

for i in range(6):
    if i == 2:
        continue  # skip printing 2
    print(i)

# what if I want to skip 2 and 4?
print('what if i want to skip 2 and 4?(in range(6))')
print('----------------------------------------------------')
for i in range(6):
    if i == 2 or i == 4 :
        continue  # skip printing 2 and 4
    print(i)

# NESTED LOOPS
print('PART 4: NESTED LOOPS')
for i in range(1, 4):  # Outer loop
    for j in range(1, 4):  # Inner loop
        print(i, "*", j, "=", i*j)
print('=========================================')
  


#reversed loop
print('PART 5: REVERSED LOOP')
for i in reversed(range(5)):
    print(i)

    #loop with condition in  comprehension
    print('PART 6: LOOP WITH CONDITION IN COMPREHENSION')
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers if x % 2 == 0]
print(squared)  # [4, 16]
""" ####################################################
 
 # A NUMBER GUESSING GAME
'''''
import random

print("Welcome to a Number Guessing Game!")
print("You will guess a number between 1 and 20.")

while True:  # outer loop for replaying the game
    # Ask difficulty
    while True:
        difficulty = input('Choose difficulty level (Hard/Medium/Easy): ').lower()
        if difficulty == "easy":
            max_attempt = 7
            break
        elif difficulty == "medium":
            max_attempt = 5
            break
        elif difficulty == "hard":
            max_attempt = 3
            break
        else:
            print('Invalid choice! Please answer with Hard/Medium/Easy.')

    secret_number = random.randint(1, 20)  # secret number for this game
    attempt = 0  # reset attempts for new game

    while attempt < max_attempt:
        try:
            guess = int(input(f'Enter your guess ({attempt+1}/{max_attempt} attempts): '))

            if guess < 1 or guess > 20:
                print('⚠️ Guess must be between 1 and 20.')
                continue  # skip counting invalid guess

            attempt += 1  # count only valid guesses

            if guess < secret_number:
                print('⬇️ Too low!')
            elif guess > secret_number:
                print('⬆️ Too high!')
            else:
                print(f'🎉 Yes! You guessed correctly in {attempt} attempts!')
                break  # exit inner loop if guessed correctly

        except ValueError:
            print('❌ Invalid input! Please enter a number.')

    else:  # runs if user didn't guess correctly
        print(f'💀 Game over! The number was {secret_number}.')

    play_again = input('Do you want to play again? (yes/no): ').lower()
    if play_again != "yes":
        print('👋 Thanks for playing the game!')
        break
'''''

'''''
#DATA STRUCTURES
#LISTS -is a collection which is ordered and changeable. Allows duplicate members.
#tuples-is a list that is ordered and unchangeable (immutable)
#DICTIONARIES-is a collection which is unordered, changeable and indexed. No duplicate members.
#SETS-is a collection which is unordered and unindexed. No duplicate members.

 
fruits.append('blueberry') # this will add 'blueberry' to the end of the list
fruits.remove('mango') # this will remove 'mango' from the list
fruits.insert(1,'strawberry')# this will insert 'strawberry' at index 1 (second position) in the list
fruits[2]='kiwi' # this will change the item at index 2 (third position) to 'kiwi'
print(fruits)

for fruit in fruits: # this will loop through each item in the list and print it
    print(fruit) # this will print each fruit in the list on a new line
 
summary of what i have learn in list:
1: list-store multiple items in a single variable
2: list is ordered, changeable and allows duplicate values
3: list is defined by square brackets []
4: list items are indexed, the first item has index 0, the second item has index 1 and so on
5: list can contain different data types

 

#TUPLES-is a list that is ordered and unchangeable (immutable)
fruits_tuple = ('banana', 'mango', 'orange', 'grape')
print(fruits_tuple[0])  # this will print the first item in the tuple which is 'banana'
print(fruits_tuple[-1]) # this will print the last item in the tuple which is 'grape'
# tuples are immutable, so we cannot change, add or remove items in a tuple
# we can only access items in a tuple
# we can loop through a tuple
for fruit in fruits_tuple:
    print(fruit)
   

#DICTIONARIES-is a collection which is unordered, changeable and indexed. No duplicate members.
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(person["name"])  # this will print 'Alice'
print(person["age"])   # this will print 30
print(person["city"])  # this will print 'New York'
# we can change the value of a key
person["age"] = 31
print(person["age"])   # this will print 31
# we can add a new key-value pair
person["country"] = "USA"
print(person["country"])  # this will print 'USA'
# we can remove a key-value pair
del person["city"]
print(person)  # this will print {'name': 'Alice', 'age': 31, 'country': 'USA'}
# we can loop through a dictionary
for key in person:
    print(key, ":", person[key])  # this will print each key and its corresponding value on a new line
    

#SETS-is a collection which is unordered and unindexed. No duplicate members.
my_set = {1, 2, 3, 4, 5}
print(my_set)  # this will print {1, 2, 3, 4, 5}
# we can add an item to a set
my_set.add(6)
print(my_set)  # this will print {1, 2, 3, 4, 5, 6}
# we can remove an item from a set
my_set.remove(3)
print(my_set)  # this will print {1, 2, 4, 5, 6}
# we can check if an item is in a set
print(4 in my_set)  # this will print True
print(3 in my_set)  # this will print False
# we can loop through a set
for item in my_set:
    print(item)  # this will print each item in the set on a new line
    
#SUMMARY OF DATA STRUCTURES
# LISTS: ordered, changeable, allows duplicates, defined by [], indexed
# TUPLES: ordered, unchangeable (immutable), allows duplicates, defined by (), indexed
# DICTIONARIES: unordered, changeable, no duplicates, defined by {}, indexed by keys
# SETS: unordered, unindexed, no duplicates, defined by {}, not indexed
# DATA STRUCTURES ARE USED TO STORE AND ORGANIZE DATA IN PYTHON. THEY HAVE DIFFERENT PROPERTIES AND USES, SO IT'S IMPORTANT TO CHOOSE THE RIGHT ONE BASED ON YOUR NEEDS.
# DATA STRUCTURES ARE FUNDAMENTAL TO PROGRAMMING AND ARE USED IN ALMOST EVERY PROGRAM TO MANAGE AND ORGANIZE DATA EFFICIENTLY. UNDERSTANDING THE DIFFERENT TYPES OF DATA STRUCTURES AND THEIR PROPERTIES IS ESSENTIAL FOR WRITING EFFECTIVE AND EFFICIENT CODE.
'''''

person = {"name": "Alice", "age": 30, "city": "New York"}

# Get all keys, values, or items
print(person.keys())    # dict_keys(['name', 'age', 'city'])
print(person.values())  # dict_values(['Alice', 30, 'New York'])
print(person.items())   # dict_items([('name', 'Alice'), ...])

# Check if key exists
if "name" in person:
    print("Name found!")

# Update multiple values
person.update({"age": 31, "job": "Engineer"})
print(person)  # {'name': 'Alice', 'age': 31, 'city': 'New York', 'job': 'Engineer'}