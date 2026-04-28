import random

print("Try to guess the number that the 20-sided dice will land on")

random_number = random.randint(1, 20)
user_number = int(input("Enter a number:")) 

print(f"The dice landed on {random_number}") 
print(f"You chose {user_number}") 

if user_number == random_number:
    print("Lucky winner!")
else:
    print("Better luck next time!")
