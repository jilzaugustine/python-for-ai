"""Write a function that checks if a word or number is a palindrome (same forward & backward)."""
word="madam"


def palindrome(word):
    new_word=""
    for i in word[::-1]:
        new_word+=i
    return new_word
reversed_word=palindrome(word)
if(reversed_word==word):
    print("It is a palindrome")
else:
    print("Not a palindrome")



