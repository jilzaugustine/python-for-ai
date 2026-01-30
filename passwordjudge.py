"""Build a function that checks if a password is “strong”:

≥8 characters

contains uppercase

contains lowercase

contains numbers

contains special characters"""
import string

password=input("enter your password")
def passwordchecker(password):
    if len(password)<8:
        print("password must need at least 8 characters")
    if not any(char.isupper() for char in password):
        print("Password must contain at least one uppercase letter")    
    if not any(char.islower() for char in password):
        print("Password must contain at least one lowercase letter")
    if not any(char.isdigit() for char in password):
        print("Password must contain at least one number")
    if not any(char in string.punctuation for char in password):
        print("Requires atleast one special character")
    else:
        print("Password is correct")
passwordchecker(password)