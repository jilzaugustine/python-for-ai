"""Print numbers 1–50, but:
– “Fizz” for multiples of 3
– “Buzz” for multiples of 5
– “FizzBuzz” for both"""

for i in range (1,51):
    if(i%3==0 and i%5==0):
        print("fizzbuzz")
    elif(i%3==0):
        print("fizz")
    elif(i%5==0):
        print("Buzz")
    else:
        print(i)


    
