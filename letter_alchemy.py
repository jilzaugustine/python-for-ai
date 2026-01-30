"""Input a string and print a new one where uppercase letters become lowercase and vice-versa—without using .swapcase()"""
str=input("enter a string:")
result=""

for ch in str:
    if ch.islower():
        ch=ch.upper()
    else:
        ch=ch.lower()
    result+=ch
print(f"Before:{str}")
print(f"After:{result}")