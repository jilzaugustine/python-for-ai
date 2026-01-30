"""Store contacts in a dictionary → name: phone number.
Allow: add, search, delete, list all."""
contacts={"Jilce":7025027169}

def add():
    name=input("enter the name")
    number=input("enter the number")
    contacts[name]=number
    return contacts
def remove():
    name=input("enter the name")
    if name in contacts:
      del contacts[name]
      return(contacts)
    else:
      print("Invalid choice")
def search():
    name=input("enter the name")
    if name in contacts:
      print("name found")
      print(contacts[name])
    else:
      print("name not fund")
def List():
    for key,value in contacts.items():
       print(key,value)
while True:
 print("select what you want to do")
 print("1.Add contact")
 print("2.Delete contact")
 print("3.Search contact")
 print("4.List all contacts")
 choice=int(input("1/2/3/4/5"))
 if choice==1:
     print(add())
 elif choice==2:
     print(remove())
 elif choice==3:
     print(search())
 elif choice==4:
     print(List())
 elif choice==5:
     print("exit")
     break
 else:
     print("invalid choice")
    