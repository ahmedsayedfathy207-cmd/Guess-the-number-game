import random
print(f"👋welcome the well guessing game")
secret = random.randint(1,50)
count = 0
while True:
     guess = input("enter the number between 1 to 50")
     guess = int(guess)
     count +=1
     if guess < secret:
         print(f"too high")
     elif guess > secret:
         print(f"too low")
     else:
         print(f"correct😍,guessed number is {count} tries")
45