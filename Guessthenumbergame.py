"""Computer generates a random number between 1 and 50. You guess until you get it right; after each guess, the program says “Too high!” or “Too low!”"""
import random
number=random.randint(1,50)

count=0
while True:
    
    try:
        guess = int(input("Guess the number: "))
    except ValueError:
        print("Please enter a valid number!")
        continue   # go back to the start of the loop

    count += 1
    if guess>number:
      print("too higher")
      count+=1
    elif guess<number:
      print("Too low")
      count+=1
    else :
       print(f"Congratulations you guessed it right in your {count}attempt ")
       break
