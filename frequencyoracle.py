"""Count how many times each element appears in a list and store it in a dictionary."""
my_list=[1,2,4,5,3,4,6,5,7,6,8,1,3]
new_dict={}
for item in my_list:
    if item in new_dict:
        new_dict[item]+=1
    else:
        new_dict[item]=1
print(new_dict)


    