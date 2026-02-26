 
# let us make a system where it ask drivers who want to join  driving competition their age and license.
 #this is basic use of if, elif and else statements.
 #let continue by trying to make a version that ask user for their age and license status.

while True:
    try:
        age = int(input("What is your age? "))
        if age < 0:
            print("Age cannot be negative.")
            continue
        break
    except ValueError:
        print("Please enter a valid number for age.")

while True:
    print("Do you have ID? 1-yes or 2-no")
    try:
        choice = int(input("Enter 1 or 2: "))
        if choice == 1:
            has_id = True
            break
        elif choice == 2:
            has_id = False
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
    except ValueError:
        print("Invalid input. Please enter a number (1 or 2).")

if age < 0:
    print("Age cannot be negative 💀!")
elif age <2:
     print("come on,you cant be a baby!😒")
elif age < 5:
    print("hey kid, kids cannot participate in adult car racing competition")
elif age < 10:
    print("Just buy the ticket and watch the competition one day, you will reach here")
elif age < 18:
    print("You are a minor, you're not allowed to drive!")
elif age > 50:
    print("You are too old!")
elif not has_id:
    print("No driving license, no entry!")
else:
    print("Entry allowed, enjoy your driving👌🙋")


#BOOLEAN LOGIC
'''''
# Example of boolean logic in Python
is_sunny = True
is_warm = False

if is_sunny and is_warm:
    print("It's a perfect day!")
elif is_sunny and not is_warm:
    print("It's sunny but cold.")
elif not is_sunny and is_warm:
    print("It's warm but cloudy.")
else:
    print("It's neither sunny nor warm.")
'''''
'''''
    # This code demonstrates the use of boolean logic with the 'and' and 'not' operators to evaluate multiple conditions and provide different outputs based on the combination of those conditions.
## The 'and' operator is used to check if both conditions are true, while the 'not' operator is used to check if a condition is false.

#LOOPS
# Example of a while loop in Python
 # print"Hi Ali!" 5 times
for _ in range (1,6):
 print(f'{_}: Hi Ali!')

 # count Hi Ali! 3 times
count = 0
while count < 3:
    print(f'{count + 1}: Hi Ali!')
    
    count += 1
'''